function pa1_gain_distribution()
% Distribution over the same 512 masks as the assumed20 rows in screen_3x3_9v.
base = fileparts(fileparts(mfilename('fullpath')));
p = pv_module_params(struct('Vmp',9,'Imp',20/9,'Voc',10.8,'Isc',2.4,'Ns',18),'nhan');
mask = (0:511)';
results = table(mask);
baseline = readtable(fullfile(base,'results','screen_3x3_9v.csv'));
for mode = ["noct","stc"]
    th = pv_thermal(char(mode));
    gain = zeros(512,1);
    for i=1:512
        G = reshape(1000-700*bitget(mask(i),9:-1:1),3,3)';
        currents = zeros(16,1);
        for code=0:15
            currents(code+1) = pv_grid_iv(13,G,pv_grid_code2sm(code,3),p,th.T(G));
        end
        gain(i) = 100*(max(currents)/currents(end)-1);
    end
    ref = baseline(strcmp(baseline.profile,'assumed20') & ...
        strcmp(baseline.thermal,mode) & baseline.Vbat==13,:);
    assert(abs(mean(gain)-ref.gain_pct)<1e-6 && nnz(gain>5)==ref.n_over5);
    results.(mode) = gain;
    fprintf('%s: mean %.5f median %.5f max %.5f\n',mode,mean(gain),median(gain),max(gain));
end
writetable(results,fullfile(base,'results','pa1_gain_distribution.csv'));
end
