function sl_report_pa1()
% Run from pvreconfig-sim: setup_path; sl_report_pa1
% Reuse the TEKI grid topology in memory only. Never save the modified models.
cfg = sl_config();
p = pv_module_params(struct('Vmp',9,'Imp',20/9,'Voc',10.8,'Isc',2.4,'Ns',18),'nhan');
cases = pv_grid_cases(3,3);
V = (0:cfg.dV:36)';
mdl = cfg.mdl_array;
configure(cfg,mdl,p);
cleanup = onCleanup(@() close_system(mdl,0));
rows = {};
for mode = ["noct","stc"]
    th = pv_thermal(char(mode));
    for level = [300 50 500]
        if mode == "stc" && level ~= 300, continue; end
        for k = [6 1:5 7:9]
            zone = k >= 2 && k <= 7;
            if ~zone && level ~= 300, continue; end
            G = cases(k).G;
            if zone, G(G==300) = level; end
            T = th.T(G);
            P = pv_grid_states(G,T,p,13);
            [~,im] = max(P(:,1));
            [peak,ib] = max(P(:,2));
            best = ib-1;
            if P(16,2) >= 0.9999*peak, best = 15; end
            runs = zeros(0,2);
            if level == 300
                codes = unique([0 6 9 15 im-1 ib-1])';
                runs = [codes, repmat(cfg.Rsw_check,numel(codes),1)];
            end
            if mode == "noct"
                codes = unique([15 best])';
                if level == 300, codes = unique([codes;0;6;9]); end
                runs = [runs; codes, repmat(cfg.Rsw,numel(codes),1)]; %#ok<AGROW>
            end
            vars = struct('G',{},'S',{},'T',{},'Rsw',{},'Vmax',{});
            for j = 1:size(runs,1)
                [~,S] = pv_grid_code2sm(runs(j,1),3);
                vars(j) = struct('G',G,'S',S,'T',T,'Rsw',runs(j,2),'Vmax',V(end));
            end
            B = sl_sweep_batch('array',vars,V);
            curves = table(V);
            for j = 1:numel(vars)
                assert(isempty(B.err{j}),'Simulation error: %s',B.err{j});
                code = runs(j,1);
                I = pv_grid_iv(V,G,pv_grid_code2sm(code,3),p,T);
                ref = metrics(V,I,cfg);
                ok = isfinite(B.I(:,j));
                assert(min(V(ok)) <= 0.1 && max(V(ok)) > 33);
                sl = metrics(V(ok),B.I(ok,j),cfg);
                err = max(100*abs(sl-ref)./max(ref,0.05*ref(1)));
                rows(end+1,:) = {cases(k).name,char(mode),level,code,best,runs(j,2)*1000, ...
                    sl(1),sl(2),sl(3),sl(4),sl(5),ref(1),ref(2),ref(3),ref(4),ref(5),err}; %#ok<AGROW>
                if runs(j,2)==cfg.Rsw
                    curves.(sprintf('P%d',code)) = V.*max(B.I(:,j),0);
                end
            end
            if k==6 && level==300 && mode=="noct"
                writetable(curves,fullfile(cfg.resdir,'sl_pa1_diagonal.csv'));
            end
            fprintf('%s %s %d, selected %d, total %d\n',cases(k).name,mode,level,best,size(rows,1));
        end
        R = cell2table(rows,'VariableNames',{'ca','nhiet','level','ma','chosen','Rsw_mOhm',...
            'Pmax_sl','P12p5_sl','P13_sl','P13p7_sl','P14p3_sl',...
            'Pmax_ref','P12p5_ref','P13_ref','P13p7_ref','P14p3_ref','lech_max_pct'});
        writetable(R,fullfile(cfg.resdir,'sl_pa1_9v.csv'));
    end
end
clear cleanup
check = R.Rsw_mOhm < 1;
fprintf('PA1: %d checks, max deviation %.6f %%\n',nnz(check),max(R.lech_max_pct(check)));
for n = [3 4]
    mdl = cfg.mdl_transient;
    if n==3
        configure(cfg,mdl,p);
    else
        mdl = cfg.mdl_transient4;
        assert(~bdIsLoaded(mdl));
        load_system(fullfile(cfg.modeldir,[mdl '.slx']));
    end
    cleanup = onCleanup(@() close_system(mdl,0));
    transient(cfg,mdl,n);
    clear cleanup
end
end

function configure(cfg,mdl,p)
assert(~bdIsLoaded(mdl),'Close the model before running this comparison.');
load_system(fullfile(cfg.modeldir,[mdl '.slx']));
[~,names] = sl_grid_names(3);
for r=1:3
    for c=1:3
        block = [mdl '/' names{r,c} '/SC'];
        sl_conf_solar(block,p);
        sl_set(block,'simulation temperature',sprintf('T(%d,%d)',r,c),'degC');
    end
end
end

function z = metrics(V,I,cfg)
m = pv_metrics(V,max(I,0),cfg.Vbat_range);
z = [m.Pmax m.Pbat(:)'];
assert(all(isfinite(z)));
end

function transient(cfg,mdl,n)
G = 1000-700*eye(n);
th = pv_thermal('noct');
bits = ones(1,(n-1)^2);
s = struct('G',G,'T',th.T(G),'Sa',bits,'Sb',0*bits,'tsw',0.01*bits,...
    'Vbat',13,'Rsw',cfg.Rsw,'Cpv',cfg.tr.Cpv,'Rline',cfg.tr.Rline,...
    'Lline',cfg.tr.Lline,'tend',cfg.tr.tend);
in = Simulink.SimulationInput(mdl);
for f = fieldnames(s)'
    in = in.setVariable(f{1},s.(f{1}),'Workspace',mdl);
end
out = sim(in);
t = out.simlog.CVS.i.series.time;
I = abs(out.simlog.CVS.i.series.values('A'));
assert(all(isfinite(I)) && t(end)>0.029);
fprintf('N=%d, before %.5f A after %.5f A\n',n,mean(I(t>0.005 & t<0.0095)),mean(I(t>t(end)-0.002)));
writetable(table(t,I),fullfile(cfg.resdir,sprintf('sl_diagonal_%dx%d_tr.csv',n,n)));
end
