function test_window_4x4()
% Synthetic signals, not measurements from the Suoer.
t=(0:1000)'/100000;
on=mod((0:1000)',100)<50;
v=34.2-21.2*on;
i=8*on;
x=pv_window_4x4(t,v,i);
assert(abs(x.power_W-52)<1e-9 && abs(x.energy_J-.52)<1e-9);
assert(abs(x.product_of_means_W-94.4)<1e-9 && abs(x.rms_A-sqrt(32))<1e-9);
% A 50 us displacement on a 1 ms square wave mispairs current and voltage.
z=pv_window_4x4(t,v,i([96:100,1:996]));
assert(abs(z.power_W-60.48)<1e-9);
y=pv_window_4x4([0 .1 .4 1],[13 13 13 13],[-1;-.8;-.2;1],[.25 1]);
assert(abs(y.power_W-3.25)<1e-9 && abs(y.energy_J-2.4375)<1e-9);
for bad = {[0 0 1],[0 NaN 1],[0 2 1]}
    rejected=false;
    try
        pv_window_4x4(bad{1},[1 2 3],[1 2 3]);
    catch
        rejected=true;
    end
    assert(rejected);
end
fprintf('Reference power %.2f W, product of means %.2f W, delayed current %.2f W.\n', ...
    x.power_W,x.product_of_means_W,z.power_W);
end
