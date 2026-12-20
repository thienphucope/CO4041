function results = compare_pwm_arrays()
% From pvreconfig-sim: addpath grid; compare_pwm_arrays();
% Same normalized shadow footprints on square arrays. Uniform irradiance
% per module approximates partial coverage, without cell-level shading.
base = fileparts(fileparts(mfilename('fullpath')));
addpath(fullfile(base,'common'),fullfile(base,'reference'));
teki = pv_module_params();
assumed = pv_module_params(struct('Vmp',9,'Imp',20/9,'Voc',10.8, ...
    'Isc',2.40,'Ns',18),'nhan');
profiles = {teki, assumed, teki};
names = ["measured6","assumed20","measured6"];
sizes = [3 3 4];
V = [12.5; 13; 14.3];
shadows = ["sun","left_half","top_left","opposite_corners"];
results = table();
for k = 1:numel(sizes)
    n = sizes(k);
    p = profiles{k};
    % Fraction of each column in the left half, and each row in the top half.
    left = min(1,max(0,n/2-(0:n-1)));
    corner = left' * left;
    masks = {zeros(n),repmat(left,n,1),corner,corner+rot90(corner,2)};
    count = 2^((n-1)^2);
    for thermal = ["noct","stc"]
        th = pv_thermal(char(thermal));
        for j = 1:numel(masks)
            G = 1000 - 700*masks{j};
            T = th.T(G);
            watts = zeros(numel(V),count);
            for code = 0:count-1
                S = pv_grid_code2sm(code,n);
                [I,v] = pv_grid_iv(V,G,S,p,T);
                % Sum the current imbalance over each group of joined nodes.
                currents = pv_module_current(v,G,T,p);
                residual = cumsum(diff(currents,1,1),2);
                assert(max(abs(residual.*[~S true(n-1,1)]),[],'all') < 1e-6);
                watts(:,code+1) = V.*I;
            end
            assert(all(watts > 0,'all'));
            if j <= 2
                assert(max(abs(watts-watts(:,end)),[],'all') < 1e-6);
            end
            ref = watts(:,end);
            best = max(watts,[],2);
            delta = best-ref;
            delta(delta < 1e-8) = 0;
            repeat = @(x) repmat(x,numel(V),1);
            block = table(repeat(n),repeat(names(k)),repeat(thermal), ...
                repeat(shadows(j)),repeat(mean(masks{j},'all')),V,ref,best, ...
                delta,100*delta./ref,'VariableNames',{'n','profile','thermal', ...
                'shadow','coverage','Vbat','TCT_W','best_W','delta_W','gain_pct'});
            results = [results; block]; %#ok<AGROW>
        end
    end
end
writetable(results,fullfile(base,'results','compare_pwm_arrays.csv'));
end
