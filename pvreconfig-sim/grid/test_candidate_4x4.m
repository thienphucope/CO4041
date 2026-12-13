function test_candidate_4x4()
%TEST_CANDIDATE_4X4  Run after run_candidate_4x4.
root = setup_path();
[cases,p,hot] = stress_inputs_4x4(root);
assert(numel(cases)==53 && hot.Voc>7 && p.Voc==8.55);
for t = [25 125]
    v = [-1 0 .12 .185 .291 .41 .47 .58 .64];
    [i,g] = stps10l60_iv(v,t);
    assert(all(i(1:2)==0) && all(diff(i(2:end))>0));
    d = (stps10l60_iv(v+1e-7,t)-stps10l60_iv(v-1e-7,t))/2e-7;
    assert(max(abs(d(3:end)-g(3:end)))<1e-5);
end
assert(abs(stps10l60_iv(.600,25)-10)<1e-9);
assert(abs(stps10l60_iv(.560,125)-10)<1e-9);
out = fullfile(root,'results');
a = readtable(fullfile(out,'candidate_4x4_switch.csv'),'TextType','string');
b = readtable(fullfile(out,'candidate_4x4_diode.csv'),'TextType','string');
c = readtable(fullfile(out,'candidate_4x4_gain.csv'),'TextType','string');
h = readtable(fullfile(out,'candidate_4x4_heat.csv'),'TextType','string');
assert(height(h)==72 && all(h.state>=0 & h.state<=511));
assert(all(h.shunt_W>=0 & h.switches_W>=0 & h.one_diode_W>=0));
assert(all(h.diodes_W>=h.one_diode_W & h.diodes_W>=.5*h.diodes_ge_500mW));
assert(all(abs(h.shunt_W-.005*h.bus_A.^2)<1e-9));
assert(all(abs(h.total_W-h.shunt_W-h.switches_W-h.diodes_W)<1e-9));
assert(all(h.state(h.mode=="TCT")==511));
for metric = ["diodes","combined","bus","reverse"]
    for model = unique(h.model)'
        for t = [25 125]
            z = h(h.model==model & h.diode_C==t & h.criterion==metric,:);
            assert(isequal(sort(z.mode),sort(["all";"best";"TCT"])));
            switch metric
                case "diodes", val = z.diodes_W;
                case "combined", val = z.total_W;
                case "bus", val = z.bus_A;
                case "reverse", val = z.reverse_V;
            end
            assert(max(val)<=val(z.mode=="all")+1e-9);
        end
    end
end
[peak,j] = max(h.total_W);
assert(abs(peak-10.1572)<.001 && h.diodes_ge_500mW(j)==8);
assert(abs(max(h.reverse_V)-9.1025)<.001 && abs(max(h.bus_A)-10.8943)<.001);
fprintf('Simultaneous heat, bus current and diode reverse voltage checks passed.\n');
assert(height(a)==108 && height(b)==18 && height(c)==162);
for k = 1:height(a)
    rc = sscanf(a.sw(k),'S%d');
    n = 3*(floor(rc/10)-1)+mod(rc,10);
    assert(bitxor(a.before(k),a.after(k))==2^(9-n) && a.after(k)>a.before(k));
end
assert(all(abs(a.pair_W - a.pair_mOhm.*a.closed_A.^2/1000)<1e-9));
assert(all(b.current_A>=0 & b.current_A<=10 & b.diode_W>=0));
assert(all(abs(c.gain_pct-100*(c.best_W./c.TCT_W-1))<1e-8));
for k = 1:3:height(b)
    assert(all(b.current_A(k)>=b.current_A(k+1:k+2)));
end
even = c.shade=="deu";
assert(nnz(even)==18 && all(abs(c.gain_pct(even))<1e-5));
% Regression witnesses for the proposed bench cases. Allow tied states.
z = a(a.model=="voc855_noct" & a.sw=="S22" & a.criterion=="current",:);
assert(height(z)==2 && all(abs(abs(z.closed_A)-5.496)<.002));
assert(all(z.bus_V==12.5 & abs(z.open_V)>13 & z.open_V.*z.closed_A>0));
d = b(b.model=="voc855_noct" & b.mode=="all",:);
assert(height(d)==2 && all(abs(d.current_A-5.417)<.002));
g = c(c.model=="hot_09dec" & c.shade=="cheo" & c.bus_V==13,:);
assert(height(g)==2 && all(g.gain_pct>12.7 & g.gain_pct<13.2));
fprintf('STPS10L60 curves, switch edges, current, dissipation and gain checks passed.\n');
end
