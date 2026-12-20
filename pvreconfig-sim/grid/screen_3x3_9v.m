function out = screen_3x3_9v()
% Sàng lọc 3x3 PWM. Chạy từ pvreconfig-sim: addpath grid; screen_3x3_9v();
% Hai mẫu 9 V 20/25 W là kịch bản giả định, chưa có đường đo của TEKI.
base = fileparts(fileparts(mfilename('fullpath')));
addpath(fullfile(base,'common'),fullfile(base,'reference'));
V = [12.5; 13; 13.5; 14; 14.3];
profiles = { 'measured6', pv_module_params()
             'Hames15', panel(9,1.70,11.3,2.12)
             'Hames10', panel(9,1.12,10.8,1.35)
             'assumed20', panel(9,20/9,10.8,2.40)
             'assumed25', panel(9,25/9,10.8,3.00)
             'derated16', panel(8,2,10.8,2.40)
             'voc10test', panel(8.25,2.2,10,2.40) };
% Với Voc 10 V, kiểm tra trần dòng tại 9 V khi Rs = 0 và Rsh vô hạn.
a = profiles{4,2}.a_ref;
fprintf('Voc 10, Isc 2.4, I(9 V) ideal bound %.4f A vs %.4f A requested\n', ...
    2.4*(1-expm1(9/a)/expm1(10/a)),20/9);
out = table();
ranking = table();
subsets = table();
for temp = ["noct","stc"]
    th = pv_thermal(char(temp));
    for k = 1:size(profiles,1)
        name = string(profiles{k,1});
        p = profiles{k,2};
        T = th.T(1000);
        vmp = fminbnd(@(v) -v.*pv_module_current(v,1000,T,p),0,p.Voc);
        imp = pv_module_current(vmp,1000,T,p);
        fprintf('%s %s Vmp %.3f Imp %.3f\n',name,temp,vmp,imp);
        P = zeros(512,16,numel(V));
        parfor b = 0:511
            G = reshape(1000-700*bitget(b,9:-1:1),3,3)';
            Tc = th.T(G);
            row = zeros(1,16,numel(V));
            for code = 0:15
                Sm = pv_grid_code2sm(code,3);
                [I,v] = pv_grid_iv(V,G,Sm,p,Tc);
                % Kiểm cân bằng tại từng nhóm nút nối ngang.
                i = pv_module_current(v,G,Tc,p);
                residual = cumsum(diff(i,1,1),2);
                assert(max(abs(residual.*[~Sm true(2,1)]),[],'all') < 1e-6);
                row(1,code+1,:) = V.*I;
            end
            P(b+1,:,:) = row;
        end
        assert(all(P(:)>0) && max(abs(P(1,:,:)-P(1,1,:)),[],'all')<1e-6);
        % Kiểm độc lập bằng hàm tham chiếu riêng cho 3x3, che tấm giữa.
        Gtest = 1000*ones(3); Gtest(2,2) = 300;
        for code = 0:15
            Iref = pv_array_iv(V,Gtest,bitget(code,4:-1:1),p,th.T(Gtest));
            assert(max(abs(V.*Iref-squeeze(P(17,code+1,:))))<1e-6);
        end
        for j = 1:numel(V)
            watts = P(:,:,j);
            best = max(watts,[],2);
            gain = 100*(best./watts(:,16)-1);
            [fixed,id] = max(mean(watts,1));
            [r,s] = compare_codes(watts,name,temp,V(j));
            ranking = [ranking; r]; %#ok<AGROW>
            subsets = [subsets; s]; %#ok<AGROW>
            one = 1+16; % chỉ che tấm giữa
            data = {name,temp,p.Vmp,p.Imp,p.Voc,p.Isc,T,vmp,imp,V(j), ...
                pv_module_current((V(j)+0.52)/2,1000,T,p),best(1), ...
                watts(one,16),best(one),mean(watts(:,16)),mean(best), ...
                mean(gain),sum(gain>5),max(gain),id-1,100*(mean(best)/fixed-1)};
            out = [out; cell2table(data,'VariableNames', ...
                {'profile','thermal','Vmp_ref','Imp_ref','Voc_ref','Isc_ref', ...
                'T_sun','Vmp_sun','Imp_sun','Vbat','I_at_bypass_est','P_full', ...
                'P_center_TCT','P_center_best','mean_TCT','mean_best', ...
                'gain_pct','n_over5','max_pct','fixed_code','gain_mean_W_vs_fixed_pct'})]; %#ok<AGROW>
        end
        disp(out(end-3,[1 2 10 12 17 18 20 21]));
    end
end
writetable(out,fullfile(base,'results','screen_3x3_9v.csv'));
writetable(ranking,fullfile(base,'results','fixed_3x3_9v.csv'));
writetable(subsets,fullfile(base,'results','subsets_3x3_9v.csv'));
end

function [r,s] = compare_codes(P,name,temp,v)
% Đếm mọi mã đồng hạng, không ưu tiên mã nhỏ khi nhiều mã cùng tốt.
best = max(P,[],2);
gain = 100*(best./P-1);
near = P >= 0.995*best;
wins = best-P < 1e-7;
mu = mean(P,1);
codes = (0:15)';
r = table(repmat(name,16,1),repmat(temp,16,1),repmat(v,16,1),codes, ...
    mu',max(mu)-mu'<1e-7,sum(wins)',sum(wins & sum(wins,2)==1)', ...
    sum(near)',mean(gain)',sum(gain>5)',max(gain)', ...
    'VariableNames',{'profile','thermal','Vbat','code','mean_W','top_mean', ...
    'ties_included','unique_best','within_0p5','gain_pct','n_over5','max_pct'});
% Mỗi mặt nạ biểu diễn nhóm mã trong 0,5% của tối ưu cho một kiểu che.
% Loại ràng buộc lặp, duyệt tập con theo số mã tăng dần.
masks = unique(near*(2.^(0:15))');
for n = 1:16
    sets = nchoosek(0:15,n);
    ok = all(bitand(sum(2.^sets,2),masks')~=0,2);
    if any(ok), break; end
end
cover = sets(find(ok,1),:);
assert(all(any(near(:,1+cover),2)));
groups = {[0 15],[0 6 9 15],cover};
labels = ["SP_TCT","SP_HC_BL_TCT","min_cover"];
s = table();
for j = 1:numel(groups)
    pick = groups{j};
    q = max(P(:,1+pick),[],2);
    row = {name,temp,v,labels(j),numel(pick),string(mat2str(pick)), ...
        mean(q),sum(q>=0.995*best),100*(mean(q)/max(mu)-1), ...
        100*(mean(best)/mean(q)-1),100*max(best./q-1)};
    s = [s; cell2table(row,'VariableNames',{'profile','thermal','Vbat','set', ...
        'size','codes','mean_W','within_0p5','gain_mean_W_vs_fixed_pct', ...
        'gain_all_vs_set_pct','max_all_vs_set_pct'})]; %#ok<AGROW>
end
end

function p = panel(vmp,imp,voc,isc)
p = pv_module_params(struct('Vmp',vmp,'Imp',imp,'Voc',voc,'Isc',isc,'Ns',18),'nhan');
[i,di] = pv_module_current(vmp,1000,25,p);
assert(abs(i-imp)<0.001 && abs(i+vmp*di)<0.001);
end
