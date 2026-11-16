function c = pv_grid_cases(R, C)
%PV_GRID_CASES  Bộ ca che bóng cho dàn R x C, cùng dạng với pv_shading_cases (3 x 3).
%   Với R = C = 3 trả về đúng 9 ca của pv_shading_cases.
%   Ca ngẫu nhiên của dàn khác 3 x 3 lấy bằng rng cố định (lặp lại được).

if R == 3 && C == 3
    c = pv_shading_cases();
    return;
end
F = 1000;  S = 300;
G0 = F * ones(R, C);
n = min(R, C);
c = struct('name', {}, 'desc', {}, 'G', {});
c(end+1) = mk('deu',        'Bức xạ đều',                     G0);
c(end+1) = mk('mot-tam',    'Một tấm (2,2) bị che',           setp(G0, 2, 2, S));
c(end+1) = mk('hai-tam',    'Hai tấm (1,1), (2,2) bị che',    setp(setp(G0, 1, 1, S), 2, 2, S));
c(end+1) = mk('hang-1',     'Che cả hàng trên',               setrow(G0, 1, S));
c(end+1) = mk('cot-1',      'Che cả cột trái',                setcol(G0, 1, S));
c(end+1) = mk('cheo',       'Che theo đường chéo',            G0 - (F - S) * eye(R, C));
c(end+1) = mk('goc-2x2',    'Che góc 2x2 trên-trái',          blk(G0, 1:2, 1:2, S));
c(end+1) = mk('bong-dai',   'Bóng dài: cột trái + cột 2 nhạt', setcol(setcol(G0, 1, S), 2, 600));
s = rng;  rng(4041);
Gr = 10 * round((300 + 700 * rand(R, C)) / 10);
rng(s);
c(end+1) = mk('ngau-nhien', 'Ngẫu nhiên (cố định)',           Gr);
if n < 2, error('pv_grid_cases: dàn cần ít nhất 2 x 2'); end
end

function s = mk(name, desc, G)
s.name = name;  s.desc = desc;  s.G = G;
end
function G = setp(G, r, c, v),   G(r, c) = v; end
function G = setrow(G, r, v),    G(r, :) = v; end
function G = setcol(G, c, v),    G(:, c) = v; end
function G = blk(G, r, c, v),    G(r, c) = v; end
