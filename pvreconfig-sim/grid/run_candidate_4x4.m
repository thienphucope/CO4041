function [pairs,diodes,gain,heat] = run_candidate_4x4(outdir)
%RUN_CANDIDATE_4X4  Static endpoints before/after closing one switch.
% From pvreconfig-sim: addpath('grid'); run_candidate_4x4();
% An optional existing directory keeps trial results separate.
root = setup_path();
if nargin==0, outdir = fullfile(root,'results'); end
assert(isfolder(outdir),'Output directory does not exist');
[cs,p,hot] = stress_inputs_4x4(root);
% Pair at Rds(max,4.5V,25C), then an approximate hot case. Diode
% junction temperatures are curve selectors, not solved temperatures.
pairs = table(); diodes = table(); gain = table(); heat = table();
for model = ["voc855_25C","voc855_noct","hot_09dec"]
    conf = p; cases = cs;
    if model == "hot_09dec"
        conf = hot; cases = cs(1:9);
    end
    conf.cellOnly = @pv_module_current;
    if isfield(conf,'current'), conf.cellOnly = conf.current; end
    conf.Is_bp = 0; % disable original bypass, including measured model
    conf.current = @with_diode;
    G = reshape([cases.G],16,[]);
    T = 25*ones(size(G));
    if model == "voc855_noct"
        th = pv_thermal('noct'); T = th.T(G);
    elseif model == "hot_09dec"
        T(:) = 54;
    end
    for corner = [1 2]
        temp = [25 125]; resistance = [.018 .024];
        conf.tj = temp(corner);
        fprintf('%s  diode curve %d C, %d patterns\n',model,conf.tj,numel(cases));
        [a,b,c,h] = sweep(cases,G,T,conf,resistance(corner));
        batch = struct('model',model,'diode_C',conf.tj, ...
            'pair_mOhm',1000*resistance(corner));
        pairs = [pairs; tagged(batch,a)]; %#ok<AGROW>
        diodes = [diodes; tagged(batch,b)]; %#ok<AGROW>
        gain = [gain; tagged(batch,c)]; %#ok<AGROW>
        heat = [heat; tagged(batch,h)]; %#ok<AGROW>
    end
end
writetable(pairs,fullfile(outdir,'candidate_4x4_switch.csv'));
writetable(diodes,fullfile(outdir,'candidate_4x4_diode.csv'));
writetable(gain,fullfile(outdir,'candidate_4x4_gain.csv'));
writetable(heat,fullfile(outdir,'candidate_4x4_heat.csv'));
end

function t = tagged(batch,t)
t = [repmat(struct2table(batch),height(t),1), t];
end

function [ip,di] = with_diode(v,G,T,p)
[ip,di] = p.cellOnly(v,G,T,p);
[ib,db] = stps10l60_iv(-v,p.tj);
ip = ip + ib;
di = di - db;
end

function [pairs,diodes,gain,heat] = sweep(cs,G,T,p,r)
n = numel(cs);
V = repelem([12.5 13 14.3],n);
G = repmat(G,1,3); T = repmat(T,1,3);
names = repmat(string({cs.name}),1,3);
m = numel(V);
u = zeros(9,m,512); i = u;
P = zeros(m,512); maxI = P; maxD = P; pad = P;
sumD = P; sumF = P; reverseV = P; hotCount = P;
for s = 0:511
    z = pv_stress_4x4(V,G,T,p,s,r);
    u(:,:,s+1) = z.Uopen;
    i(:,:,s+1) = z.Iclosed;
    P(:,s+1) = (V.*z.I)';
    ib = stps10l60_iv(-z.Vpanel,p.tj);
    assert(all(ib<=10,'all'),'Diode range exceeded');
    [maxI(:,s+1),pad(:,s+1)] = max(ib,[],1);
    watts = -z.Vpanel.*ib;
    maxD(:,s+1) = max(watts,[],1);
    sumD(:,s+1) = sum(watts,1);
    sumF(:,s+1) = z.loss;
    reverseV(:,s+1) = max(z.Vpanel,[],1);
    hotCount(:,s+1) = sum(watts>=0.5,1);
end
P(P < -1e-6) = NaN;
[best,idx] = max(P,[],2,'omitnan');
tct = P(:,512);
assert(all(isfinite(tct)) && all(best>=tct));
% Every one-bit closing edge occurs exactly once. Voltage before and
% current after are different DC solutions; never use their product as
% dissipation or a pulse rating. Keep extreme witnesses for a bench test.
pairs = table();
for k = 1:9
    bit = 2^(9-k); s0 = find(bitand(0:511,bit)==0); s1 = s0+bit;
    a = reshape(u(k,:,s0),m,[]);
    b = reshape(i(k,:,s1),m,[]);
    valid = isfinite(P(:,s0)) & isfinite(P(:,s1));
    a(~valid) = NaN; b(~valid) = NaN;
    assert(all(a(valid).*b(valid)>=-1e-6),'Unphysical flow direction');
    [~,va] = max(abs(a(:)),[],'omitnan');
    [~,ia] = max(abs(b(:)),[],'omitnan');
    j = [va; ia]; [row,col] = ind2sub(size(a),j);
    labels = ["S11","S12","S13","S21","S22","S23","S31","S32","S33"];
    pairs = [pairs;table(repmat(labels(k),2,1),["voltage";"current"], ...
        names(row)',V(row)',s0(col)'-1,s1(col)'-1,a(j),b(j),r*b(j).^2, ...
        'VariableNames',{'sw','criterion','shade','bus_V','before','after', ...
        'open_V','closed_A','pair_W'})]; %#ok<AGROW>
end
maxI(~isfinite(P)) = NaN;
maxD(~isfinite(P)) = NaN;
chosen = sub2ind(size(P),(1:m)',idx);
% Only the first nine cases have the same coverage in all three models.
diodes = table(); heat = table();
busA = P./V(:);
shunt = 0.005*busA.^2;
total = sumD+sumF+shunt;
% Keep the actual simultaneous contributors at each peak, not a sum of
% maxima from unrelated states. Only include points delivering bus power.
metrics = {sumD,total,busA,reverseV};
labels = ["diodes","combined","bus","reverse"];
for mode = ["all","best","TCT"]
    switch mode
        case "all", ids = find(isfinite(P));
        case "best", ids = chosen;
        case "TCT", ids = (511*m+1:512*m)';
    end
    for k = 1:numel(metrics)
        [~,pos] = max(metrics{k}(ids));
        j = ids(pos);
        [row,s] = ind2sub(size(P),j);
        heat = [heat; table(mode,labels(k),names(row),V(row),s-1,busA(j), ...
            reverseV(j),hotCount(j),maxD(j),sumD(j),sumF(j),shunt(j),total(j), ...
            'VariableNames',{'mode','criterion','shade','bus_V','state','bus_A', ...
            'reverse_V','diodes_ge_500mW','one_diode_W','diodes_W','switches_W', ...
            'shunt_W','total_W'})]; %#ok<AGROW>
    end
    [~,pos] = max(maxI(ids)); j = ids(pos);
    [row,s] = ind2sub(size(P),j);
    [l,c] = ind2sub([4 4],pad(j));
    diodes = [diodes; table(mode,names(row),V(row),s-1,"D"+string(l)+string(c), ...
        maxI(j),maxD(j),P(j),'VariableNames',{'mode','shade','bus_V','state', ...
        'diode','current_A','diode_W','array_W'})]; %#ok<AGROW>
end
q = find(mod(0:m-1,n)<9);
assert(all(tct(q)>0));
gain = table(names(q)',V(q)',idx(q)-1,best(q),tct(q),100*(best(q)./tct(q)-1), ...
    'VariableNames',{'shade','bus_V','state','best_W','TCT_W','gain_pct'});
end
