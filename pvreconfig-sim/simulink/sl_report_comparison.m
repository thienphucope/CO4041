function sl_report_comparison()
% setup_path; sl_report_comparison
% Complete the PA2 standard configurations at 20 mOhm and export matched curves.
cfg = sl_config();
cases = pv_grid_cases(4,4);
th = pv_thermal('noct');
V = (0:cfg.dV:cfg.vmax(4))';
rows = {};
for k = [6 1:5 7:9]
    G = cases(k).G;
    codes = [341 170];
    if k==6, codes = [codes 0 511]; end
    vars = struct('G',{},'S',{},'T',{},'Rsw',{},'Vmax',{});
    for j=1:numel(codes)
        [~,S] = pv_grid_code2sm(codes(j),4);
        vars(j) = struct('G',G,'S',S,'T',th.T(G),'Rsw',cfg.Rsw,'Vmax',V(end));
    end
    B = sl_sweep_batch('array4',vars,V);
    curves = table(V);
    for j=1:numel(codes)
        assert(isempty(B.err{j}),'Simulation error: %s',B.err{j});
        P = V.*max(B.I(:,j),0);
        assert(isfinite(P(V==13)) && P(V==13)>0);
        rows(end+1,:) = {cases(k).name,codes(j),cfg.Rsw*1000,P(V==13)}; %#ok<AGROW>
        curves.(sprintf('P%d',codes(j))) = P;
    end
    if k==6, writetable(curves,fullfile(cfg.resdir,'sl_pa2_diagonal.csv')); end
end
writetable(cell2table(rows,'VariableNames',{'ca','ma','Rsw_mOhm','P13_sl'}),...
    fullfile(cfg.resdir,'sl_pa2_standard.csv'));
end
