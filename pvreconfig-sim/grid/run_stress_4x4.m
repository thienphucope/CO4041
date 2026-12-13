function [stress,gains] = run_stress_4x4()
%RUN_STRESS_4X4  From pvreconfig-sim: addpath('grid'); run_stress_4x4();
% Sweep every switch state, NOT every shading pattern. Steady state only.
root = setup_path();
[cases,p,hot] = stress_inputs_4x4(root);
stress = table(); gains = table();
for scenario = ["voc855_25C","voc855_noct","hot_09dec"]
    model = p;
    cs = cases;
    if scenario == "hot_09dec"
        model = hot;
        cs = cases(1:9); % only G >= 300 for the scaled empirical model
    end
    G = reshape([cs.G],16,[]);
    T = 25*ones(size(G));
    if scenario == "voc855_noct"
        th = pv_thermal('noct');
        T = th.T(G);
    elseif scenario == "hot_09dec"
        T(:) = 54;
    end
    % R per pair, not per MOSFET. Fixed test values, not part ratings.
    for r = [0 .004 .040]
        V = [12.5 13 14.3];
        if r == 0 && scenario ~= "hot_09dec", V = [12.5 13 14.3 0 NaN]; end
        fprintf('%s, pair %.0f mOhm, %d cases x %d points x 512 states\n', ...
            scenario,1000*r,numel(cs),numel(V));
        [s,g] = sweep(scenario,cs,V,G,T,model,r);
        stress = [stress;s]; gains = [gains;g]; %#ok<AGROW>
    end
end
out = fullfile(root,'results');
writetable(stress,fullfile(out,'stress_4x4.csv'));
writetable(gains,fullfile(out,'gain_4x4_ron.csv'));
end

function [stats,gains] = sweep(name,cs,points,G,T,p,r)
n = numel(cs);
V = repelem(points,n);
G = repmat(G,1,numel(points));
T = repmat(T,1,numel(points));
names = repmat(string({cs.name}),1,numel(points));
P = nan(512,numel(V)); heat = P; bus = P;
% Nine currents, nine blocking voltages, peak panel branch, bypass, bus
% current and total pair dissipation. Retain the operating point for each.
values = zeros(22,numel(V),512);
for state = 0:511
    z = pv_stress_4x4(V,G,T,p,state,r);
    j = state+1;
    bus(j,:) = z.V;
    P(j,:) = z.I.*z.V;
    heat(j,:) = z.loss;
    vt = p.n_bp*p.kB*(T+273.15)/p.q;
    bypass = p.Is_bp*expm1(-z.Vpanel./vt);
    values(:,:,j) = [abs(z.Iclosed);abs(z.Uopen);max(abs(z.Ipanel),[],1); ...
        max(max(bypass,0),[],1);abs(z.I);z.loss];
    values(:,z.I < -1e-7,j) = NaN; % externally driven array
end
keys = "S"+string([11 12 13 21 22 23 31 32 33]);
metrics = [keys+"_A",keys+"_V","panel_A","bypass_A","array_A","pairs_W"]';
stats = table();
for mode = ["pwm","short","open"]
    switch mode
        case "pwm", cols = find(V>0);
        case "short", cols = find(V==0);
        case "open", cols = find(isnan(V));
    end
    if isempty(cols), continue; end
    [peak,k] = max(reshape(values(:,cols,:),22,[]),[],2,'omitnan');
    [c,s] = ind2sub([numel(cols),512],k);
    pos = reshape(cols(c),[],1);
    idx = sub2ind(size(bus),s,pos);
    stats = [stats; table(repmat(name,22,1),repmat(1000*r,22,1),repmat(mode,22,1), ...
        metrics,peak,names(pos)',s-1,bus(idx),'VariableNames', ...
        {'model','pair_mOhm','mode','metric','peak','shade','state','bus_V'})]; %#ok<AGROW>
end
% Compare delivered powers after re-solving the network with finite Ron.
% Skip zero-output TCT cases. Only report gain for the nine standard cases.
ix = find(V>0 & mod(0:numel(V)-1,n)<9 & P(512,:)>1e-6);
[best,s] = max(P(:,ix),[],1);
tct = P(512,ix);
loss = heat(sub2ind(size(heat),s,ix));
gains = table(repmat(name,numel(ix),1),repmat(1000*r,numel(ix),1),names(ix)', ...
    V(ix)',tct',best',s'-1,100*(best'./tct'-1),loss',heat(512,ix)', ...
    'VariableNames',{'model','pair_mOhm','shade','bus_V','TCT_W','best_W', ...
    'state','gain_pct','best_pairs_W','TCT_pairs_W'});
end
