function test_stress_4x4()
%TEST_STRESS_4X4  Compare ideal switch results with the original grid solver.
setup_path();
p = pv_module_params(struct('Voc',8.55,'Vmp',8.55*6/7.2,'bypass','cu'), 'nhan');
cs = pv_grid_cases(4,4);
th = pv_thermal('noct');
V = [12.5 13 14.3];
err = zeros(1,3);
for k = [2 5 7 9]
    G = cs(k).G; T = th.T(G);
    for state = [0 511 170 341 2.^(8:-1:0) 73 291]
        sm = reshape(bitget(state,9:-1:1),3,3)';
        [I,v] = pv_grid_iv(V,G,sm,p,T);
        z = pv_stress_4x4(V,repmat(G(:),1,3),repmat(T(:),1,3),p,state,0);
        node = V(2)-cumsum(v(1:3,:,2),1);
        u = -diff(node,1,2);
        ip = pv_module_current(v(:,:,2),G,T,p);
        flow = cumsum(diff(ip,1,1),2);
        expected = reshape(flow(:,1:3)',9,1);
        err = max(err,[max(abs(I'-z.I)),max(abs(v(:)-z.Vpanel(:))), ...
            max(abs([reshape(u',9,1)-z.Uopen(:,2); expected-z.Iclosed(:,2)]))]);
    end
end
assert(all(err < 1e-6),'Reference mismatch');
fprintf('Max errors vs pv_grid_iv (array A, panel V, switch V or A): %.3g %.3g %.3g\n',err);
G = 1000*ones(16,3);
for r = [0 .004 .04]
    z = pv_stress_4x4([0 13 NaN],G,25*ones(size(G)),p,511,r);
    assert(abs(z.I(1)-4*p.Isc)<1e-6 && abs(z.V(3)-4*p.Voc)<1e-4);
    assert(max(abs(z.Iclosed),[],'all')<1e-6 && max(z.loss)<1e-8);
    % Reflection left/right changes the sign of every horizontal flow.
    G1 = cs(9).G; G2 = fliplr(G1);
    a = pv_stress_4x4(13,G1(:),25*ones(16,1),p,256,r);
    b = pv_stress_4x4(13,G2(:),25*ones(16,1),p,64,r);
    assert(abs(a.Iclosed(1))>1e-3 && abs(a.Iclosed(1)+b.Iclosed(3))<1e-6);
    assert(abs(a.I-b.I)<1e-6 && abs(a.loss-b.loss)<1e-6);
end
fprintf('Short, open, uniform and reflection checks passed.\n');

% Reproduce three high-stress cases with the original solver as well.
edge = 1000*[1 0 0 0; 0 1 1 1; 0 1 1 1; 0 1 1 1];
split = 1000*[0 0 1 1; 0 0 1 1; 1 1 0 0; 1 1 0 0];
for state = [448 224 59]
    G = split; T = th.T(G);
    if state == 448, G = edge; T = 25*ones(4); end
    sm = reshape(bitget(state,9:-1:1),3,3)';
    [~,v] = pv_grid_iv(12.5,G,sm,p,T);
    z = pv_stress_4x4(12.5,G(:),T(:),p,state,0);
    assert(max(abs(z.Vpanel-v(:)))<1e-6);
    ip = pv_module_current(v,G,T,p);
    flow = cumsum(diff(ip,1,1),2);
    assert(max(abs(z.Iclosed-reshape(flow(:,1:3)',9,1)))<1e-6);
    if state == 448
        assert(abs(flow(1,1)+4.04995)<1e-4);
    elseif state == 224
        ib = p.Is_bp*expm1(-v(2,2)/(p.n_bp*p.kB*(T(2,2)+273.15)/p.q));
        assert(abs(ib-5.41578)<1e-4);
    else
        assert(abs(flow(2,2)-5.49759)<1e-4);
    end
end
fprintf('High-stress cases for S11, D22 and S22 passed.\n');
end
