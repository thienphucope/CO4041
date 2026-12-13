function [cases,p,hot] = stress_inputs_4x4(root)
%STRESS_INPUTS_4X4  Identical shading and panel models for both PCB sweeps.
cases = stress_cases();
% Sensitivity scenario following run_voc_meas. Not a fit to the hot panel.
p = pv_module_params(struct('Voc',8.55,'Vmp',8.55*6/7.2,'bypass','cu'), 'nhan');
hot = measured_curve(root,p);
end

function cs = stress_cases()
cs = pv_grid_cases(4,4);
F = ones(4);
for j = 1:16
    [l,c] = ind2sub([4 4],j);
    g = F; g(j) = 0;
    cs(end+1) = pattern(sprintf('dark-%d%d',l,c),g); %#ok<AGROW>
end
for l = 1:4
    g = F; g(l,:) = 0;
    cs(end+1) = pattern(sprintf('row-%d',l),g); %#ok<AGROW>
    cs(end+1) = pattern(sprintf('col-%d',l),g'); %#ok<AGROW>
end
% Opposite shadows on either side of a node, including different widths.
for l = 1:3
    for c = 1:3
        g = F; g(1:l,1:c) = 0; g(l+1:end,c+1:end) = 0;
        cs(end+1) = pattern(sprintf('split-%d%d',l,c),g); %#ok<AGROW>
        cs(end+1) = pattern(sprintf('inv-%d%d',l,c),1-g); %#ok<AGROW>
    end
end
cs(end+1) = pattern('checker',mod((1:4)'+(1:4),2));
cs(end+1) = pattern('diagonal',F-eye(4));
end

function c = pattern(label,g)
c = struct('name',label,'desc','0 or 1000 W/m2','G',1000*g);
end

function p = measured_curve(root,p)
% Same normalisation as uoc-nhanh/duong_do.py, no use of rejected A/B fits.
file = fullfile(root,'..','panel-characteristics','tam-1','2026-12-09','diem.csv');
a = readcell(file,'Delimiter',',','Encoding','UTF-8');
row = @(key) cell2mat(a(strcmp(a(:,1),key),2:end));
isc = (row('Isc (A)') + row('Isc sau (A)'))/2;
p.Voc = mean(row('Voc (V)'));
[p.v,k] = sort([0 row('V (V)') p.Voc]);
iq = [2.05 row('I (A)').*2.05./isc 0];
p.i = iq(k);
p.slope = diff(p.i)./diff(p.v);
assert(numel(p.v)==12 && all(p.slope<0),'Review measured I-V data');
p.current = @measured_current;
end

function [i,di] = measured_current(v,G,T,p)
% Scale I with G. Continue end slopes outside measured span, add bypass.
k = discretize(v,[-Inf p.v(2:end-1) Inf]);
di = p.slope(k).*G/1000;
i = p.i(k).*G/1000 + di.*(v-p.v(k));
vt = p.n_bp*p.kB*(T+273.15)/p.q;
ib = p.Is_bp*exp(-v./vt);
i = i + ib - p.Is_bp;
di = di - ib./vt;
end
