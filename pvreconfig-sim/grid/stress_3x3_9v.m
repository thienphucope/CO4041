function result = stress_3x3_9v()
% From pvreconfig-sim: addpath grid; stress_3x3_9v();
% Static extrema for assumed20 only. Ideal ties, no fault or PWM transient.
root = fileparts(fileparts(mfilename('fullpath')));
addpath(fullfile(root,'common'),fullfile(root,'reference'));
p = pv_module_params(struct('Vmp',9,'Imp',20/9,'Voc',10.8,'Isc',2.40,'Ns',18),'nhan');
assert(p.bp_Tfix);
vt = p.n_bp*p.kB*(25+273.15)/p.q;
V = [0;12.5;13;13.5;14;14.3];
names = ["tie_A","open_V","bypass_A","diode_W","diodes_W","branch_A","bus_A"];
result = table();
for mode = ["stc","noct"]
    th = pv_thermal(char(mode));
    peak = -inf(numel(names),numel(V));
    mask = peak; state = peak; row = peak; col = peak;
    for b = 0:511
        G = reshape(1000-700*bitget(b,9:-1:1),3,3)';
        T = th.T(G);
        for c = 0:15
            sm = pv_grid_code2sm(c,3);
            [I,v] = pv_grid_iv(V,G,sm,p,T);
            i = pv_module_current(v,G,T,p);
            % KCL: sum injections left of each cut. No current on open cuts.
            q = cumsum(diff(i,1,1),2);
            assert(max(abs(q.*[~sm true(2,1)]),[],'all') < 1e-6);
            u = diff(cumsum(v(1:2,:,:),1),1,2);
            assert(max(abs(u.*sm),[],'all') < 1e-6);
            assert(max(abs(squeeze(sum(i.*v,[1 2]))-I.*V)) < 1e-5);
            ib = max(0,p.Is_bp*expm1(-v./vt));
            heat = max(0,-v.*ib);
            data = {abs(q(:,1:2,:).*sm),abs(u.*~sm),ib,heat,sum(heat,[1 2]),abs(i),reshape(abs(I),1,1,[])};
            for k = 1:numel(names)
                z = data{k};
                [m,idx] = max(reshape(z,[],numel(V)),[],1);
                take = m > peak(k,:);
                peak(k,take) = m(take); mask(k,take) = b; state(k,take) = c;
                [r,h] = ind2sub([size(z,1),size(z,2)],idx(take));
                row(k,take) = r; col(k,take) = h;
            end
        end
    end
    assert(all(isfinite(peak),'all'));
    if mode=="stc", assert(abs(peak(end,1)-7.2)<0.01); end
    % row,col = panel / tie location. Zero for array-wide totals.
    row([5 7],:) = 0; col([5 7],:) = 0;
    [a,d] = ndgrid(1:numel(names),1:numel(V));
    result = [result;table(repmat(mode,numel(a),1),V(d(:)),reshape(names(a(:)),[],1), ...
        peak(:),mask(:),state(:),row(:),col(:),'VariableNames', ...
        {'thermal','V','metric','value','shade_mask','code','row','col'})]; %#ok<AGROW>
end
writetable(result,fullfile(root,'results','stress_3x3_9v.csv'));
end
