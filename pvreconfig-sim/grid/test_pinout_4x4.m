function test_pinout_4x4(folder)
%TEST_PINOUT_4X4  Check Phase 3 design files against the saved MATLAB sweep.
% No hardware access. A different folder may be supplied for negative tests.
base = fileparts(mfilename('fullpath'));
if nargin == 0
    folder = fullfile(base, '..', '..', 'docs', 'pcb', 'phase3');
end
ref = load(fullfile(base, '..', 'results', 'exhaustive_4x4.mat'), 'SmAll');
assert(isequal(size(ref.SmAll), [3 3 512]));
pins = rows('pinout',44,5);
sw = rows('switches',9,7);
nets = rows('netlist',108,2);
states = rows('states',512,4);
assert(numel(unique(nets(:,1))) == height(nets) && ~any(nets(:,1) == "NC"));
terminal = strings(0,1);
signal = strings(0,1);
for i = 1:height(nets)
    t = split(nets(i,2));
    assert(numel(t) >= 2);
    terminal = [terminal; t(:)]; %#ok<AGROW>
    signal = [signal; repmat(nets(i,1),numel(t),1)]; %#ok<AGROW>
end
assert(numel(terminal) == 423 && numel(unique(terminal)) == 423, 'Missing or duplicate terminal');
assert(~any(terminal == "U_MEAS.3"), 'ALERT must be NC');
% Independent header reference from Espressif DevKitC-1 v1.1, socket order.
j1 = split("3V3 3V3 EN 4 5 6 7 15 16 17 18 8 3 46 9 10 11 12 13 14 5V GND");
j3 = split("GND 43 44 1 2 42 41 40 39 38 37 36 35 0 45 48 47 21 20 19 GND GND");
idx = (1:22)';
assert(isequal(pins(:,1),repelem(["J1";"J3"],22)));
assert(isequal(pins(:,2:4),[string([idx;idx]) string([idx;45-idx]) [j1;j3]]));
socket = pins(:,1) + "." + pins(:,2);
for i = 1:44
    if pins(i,5) == "NC"
        assert(~any(terminal == socket(i)));
    else
        check(pins(i,5), socket(i));
    end
end
assert(nnz(pins(:,5) ~= "NC") == 18);
check("GND_USB","J1.22 J3.1 J3.21 J3.22 PS_ISO.1 U_ISO.4 C_ISO1.2 C_PS_IN.2");
check("5V_USB","J1.21 PS_ISO.2 C_PS_IN.1");
check("3V3_USB","J1.1 J1.2 U_ISO.1 RPU1.1 RPU2.1 C_ISO1.1");
check("V_RAW","PS_ISO.4 U_LDO.2 R_LOAD.1 C_PS_OUT.1 C_LDO_IN.1");
check("PV_MINUS","PS_ISO.3 U_ISO.5 U_LDO.1 U_MEAS.1 U_MEAS.2 U_MEAS.7 J_OUT.2 D_TVS.2");
check("PV_MINUS","C_INA.2 C_ISO2.2 R_LOAD.2 C_PS_OUT.2 C_LDO_IN.2 C_LDO_OUT.2");
check("3V3_PV","U_MEAS.6 U_LDO.3 U_ISO.8 RPU3.1 RPU4.1 C_ISO2.1 C_INA.1 C_LDO_OUT.1");
check("SDA_USB","J1.12 U_ISO.2 RPU1.2");
check("SCL_USB","J1.15 U_ISO.3 RPU2.2");
check("SDA_PV","U_ISO.7 U_MEAS.4 RPU3.2");
check("SCL_PV","U_ISO.6 U_MEAS.5 RPU4.2");
check("PV_ARRAY_PLUS","U_MEAS.8 R_SHUNT.1 R_F1.1");
check("PV_SHUNT_OUT","R_SHUNT.2 R_F2.1 F1.1");
check("PV_OUT_PLUS","F1.2 J_OUT.1 D_TVS.1");
check("SENSE_P","R_F1.2 U_MEAS.10 C_F1.1");
check("SENSE_N","R_F2.2 U_MEAS.9 C_F1.2");

for c = 1:4
    chain = ["PV_ARRAY_PLUS"; "N"+(1:3)'+"_"+c; "PV_MINUS"];
    for r = 1:4
        k = string(r)+c;
        check(chain(r), "J_P"+k+".1 D"+k+".K");
        check(chain(r+1), "J_P"+k+".2 D"+k+".A");
    end
end
gpio = str2double(sw(:,3));
assert(isequal(gpio,[4 5 6 7 10 11 12 13 14]'));
assert(isequal(str2double(sw(:,1)),(8:-1:0)'));
[found, pos] = ismember(sw(:,4),socket);
assert(all(found) && isequal(pins(pos,4),string(gpio)), 'GPIO/socket mismatch');
for i = 1:9
    l = ceil(i/3);
    c = mod(i-1,3)+1;
    k = string(l)+c;
    assert(isequal(sw(i,[2 5 6 7]), ["S"+k "CMD_S"+k "N"+l+"_"+c "N"+l+"_"+(c+1)]));
    check(sw(i,5),sw(i,4)+" RIN"+k+".1");
    check("BUF_"+k,"RIN"+k+".2 RPD"+k+".1 QB"+k+".1");
    check("GND_USB","RPD"+k+".2 QB"+k+".2");
    check("5V_USB","R_S"+k+".1 RLED"+k+".1");
    check("IF_"+k,"R_S"+k+".2 U_S"+k+".1");
    check("LED_A_"+k,"RLED"+k+".2 LED"+k+".2");
    check("SINK_"+k,"QB"+k+".3 U_S"+k+".2 LED"+k+".1");
    check("SRC_"+k,"U_S"+k+".3");
    check("DRV_"+k,"U_S"+k+".4");
    for side = 1:2
        q = k + char('A'+side-1);
        check("DRV_"+k,"RG"+q+".1");
        check("G_"+q,"RG"+q+".2 Q"+q+".1 CGS"+q+".1");
        check(sw(i,5+side),"Q"+q+".2");
        check("SRC_"+k,"Q"+q+".3 CGS"+q+".2");
    end
end

% GPIO mask -> active switch endpoints -> MATLAB Sm(l,c), including asymmetric codes.
masks = hex2dec(extractAfter(states(:,4),"0x"));
assert(isequal(str2double(states(:,1)),(0:511)') && numel(unique(masks)) == 512);
assert(isequal(states(:,3),string(dec2bin(0:511,9))));
assert(all(bitand(masks,hex2dec('7CF0')) == masks));
for s = 0:511
    active = logical(bitget(masks(s+1),gpio+1));
    actual = false(3);
    for i = find(active(:))'
        l = str2double(extractBetween(sw(i,6),2,2));
        c = str2double(extractAfter(sw(i,6),"_"));
        actual(l,c) = true;
    end
    assert(isequal(actual,logical(ref.SmAll(:,:,s+1))), 'Different wiring at s=%d',s);
end
assert(isequal(masks(2.^(8:-1:0)+1),2.^gpio));
sample = [0 511 341 170]' + 1;
assert(isequal(states(sample,2),["SP";"TCT";"BL";"HC"]));
assert(isequal(masks(sample),[0;31984;21584;10400]));
fprintf('PASS: 44 pins, %d nets, %d terminals, 16 panels, 9 one-hot, SP/TCT/BL/HC, 512/512 SmAll.\n', ...
    height(nets),numel(terminal));

    function a = rows(file,n,w)
        lines = readlines(fullfile(folder, [file '.csv']), 'EmptyLineRule','skip');
        a = split(lines(2:end),',');
        assert(isequal(size(a),[n w]),'Invalid CSV shape for %s',file);
    end

    function check(net, list)
        expected = split(list);
        assert(all(ismember(expected,terminal(signal == net))), 'Check %s on %s',list,net);
    end
end
