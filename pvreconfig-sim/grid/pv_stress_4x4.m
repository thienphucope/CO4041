function out = pv_stress_4x4(V, G, T, p, state, Ron)
%PV_STRESS_4X4  Static KCL, 4x4 array. One column per operating point.
% V: row of bus voltages (NaN = open circuit). G,T: 16 x N in MATLAB
% panel order G(:). state: 0..511. Ron: ohms per closed pair, 0 = ideal.
% Output rows S11,S12,...,S33, positive from left to right. Optional
% p.current(v,G,T,p) must also return dI/dV and include the bypass path.
assert(isscalar(state) && state == fix(state) && state >= 0 && state <= 511);
assert(isscalar(Ron) && isfinite(Ron) && Ron >= 0);
assert(isrow(V) && isequal(size(G),[16 numel(V)]) && isequal(size(G),size(T)));
on = logical(bitget(state,9:-1:1));
% Incidence matrices: nodes N1_1..N3_4 in row order, then PV+, PV-.
node = [13*ones(1,4); reshape(1:12,4,3)'; 14*ones(1,4)];
E = eye(14);
A = E(:,node(1:4,:)) - E(:,node(2:5,:));
left = reshape(node(2:4,1:3)',1,[]);
B = E(:,left) - E(:,left+1);
% Contract only adjacent closed switches in a row for ideal contacts.
start = true(1,13);
if Ron == 0, start(left(on)+1) = false; end
idx = cumsum(start);
C = full(sparse(idx,1:13,1));
D = C*A(1:13,:);
L = zeros(idx(end));
if Ron > 0
    links = C*B(1:13,on);
    L = (links*links')/Ron;
end

fixed = isfinite(V);
current = @pv_module_current;
if isfield(p,'current'), current = p.current; end
v0 = V;
v0(~fixed) = 4*p.Voc;
x = [repelem([.75;.50;.25],4); 1] * v0;
x = x(start,:);
for it = 1:160
    vp = D'*x;
    [ip,slope] = current(vp,G,T,p);
    f = D*ip - L*x;
    f(end,fixed) = x(end,fixed)-V(fixed);
    if max(abs(f),[],'all') < 1e-8, break; end
    % Independent Newton systems for all shading cases and bus voltages.
    J = pagemtimes(D .* reshape(slope,1,16,[]), D') - L;
    J(end,:,fixed) = 0;
    J(end,end,fixed) = 1;
    dx = reshape(pagemldivide(J,reshape(-f,size(x,1),1,[])),size(x));
    x = x + dx ./ max(1,max(abs(D'*dx),[],1)/0.45);
end
residual = max(abs(f),[],'all');
assert(residual < 1e-8,'Newton failed for state %d, Ron=%g, residual=%g',state,Ron,residual);
vnode = [x(idx,:); zeros(1,numel(V))];
u = B'*vnode;
% Current through each cut equals total injection to its left. This
% includes bypass and reverse current. Every open cut must carry zero.
injection = A*ip;
flow = cumsum(reshape(injection(1:12,:),4,3,[]),1);
i = reshape(flow(1:3,:,:),9,[]);
assert(all(abs(i(~on,:)) < 1e-6,'all') && all(abs(u(on,:)-Ron*i(on,:)) < 1e-6,'all'));
i(~on,:) = 0;
ib = injection(13,:);
loss = Ron*sum(i.^2,1);
assert(all(abs(sum(vp.*ip,1) - x(end,:).*ib - loss) < 1e-5),'Power balance failed');
out = struct('V',x(end,:),'I',ib,'Iclosed',i,'Uopen',u.*(~on(:)), ...
    'Vpanel',vp,'Ipanel',ip,'loss',loss,'residual',residual);
end
