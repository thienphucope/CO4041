import sys, pathlib

out = pathlib.Path(sys.argv[1])

LO, HI, HI65 = 'cần V < 4 V', 'cần V > 7 V', 'cần V > 6,5 V'
NK = 'nếu kịp'
T11 = '25'
BLANK = ('', '')
# Thứ tự: 3 tải đầu trải đều đường cong (áp thấp, quanh MPP, áp cao), rồi lấp vào giữa.
MANH = [('T1', '1,79', LO), ('T5', '3,75'), ('T9', '10', HI), ('T8', '6,8'), ('T3', '2,78'), ('T7', '4,7'),
        ('T4', '3,20', NK), ('T2', '2,42', NK), ('T10', '15', NK), BLANK]
DAY_DU = [('T1', '1,79', LO), ('T5', '3,75'), ('T9', '10', HI), ('T8', '6,8'), ('T3', '2,78'), ('T10', '15'),
          ('T2', '2,42'), ('T7', '4,7'), ('T4', '3,20'), ('T6', '4,05', NK), ('T11', T11, NK)]
LECH45 = [('T2', '2,42', LO), ('T7', '4,7'), ('T11', T11, HI), ('T9', '10'), ('T5', '3,75'), ('T8', '6,8'),
          ('T10', '15', NK), ('T3', '2,78', NK), BLANK]
LECH65 = [('T4', '3,20', LO), ('T8', '6,8'), ('T11', T11, HI65), ('T10', '15'), ('T9', '10'), ('T7', '4,7'),
          BLANK, BLANK]
TRONG = [BLANK] * 11


def tai_text(rows):
    must = [r[0] for r in rows if r[0] and (len(r) < 3 or r[2] != NK)]
    opt = [r[0] for r in rows if r[0] and len(r) > 2 and r[2] == NK]
    return ', '.join(must) + (f" (+ {', '.join(opt)})" if opt else '')

TEMPS = [('Mát', 'dưới 40 °C', 'Trong bóng râm từ'),
         ('Ấm', '40–50 °C', 'Phơi nắng từ'),
         ('Nóng', '50–60 °C', 'Phơi nắng từ'),
         ('Rất nóng', 'từ 60 °C', 'Phơi nắng từ')]
SUNS = [('mạnh', 'vuông góc'), ('vừa', 'lệch 45°'), ('yếu', 'lệch 65°')]
PRIO = {('Mát', 'mạnh'): '1', ('Nóng', 'mạnh'): '1', ('Nóng', 'vừa'): '1', ('Nóng', 'yếu'): '1',
        ('Rất nóng', 'mạnh'): '2', ('Ấm', 'mạnh'): '2', ('Rất nóng', 'yếu'): '3 (nếu gặp)'}

blocks = []
n = 0
for t, trange, since in TEMPS:
    for s, huong in SUNS:
        n += 1
        full = s == 'mạnh' and t in ('Nóng', 'Rất nóng')
        rows = DAY_DU if full else {'mạnh': MANH, 'vừa': LECH45, 'yếu': LECH65}[s]
        blocks.append(dict(code=f'L{n}', t=t, trange=trange, s=s, huong=huong, since=since,
                           rows=rows, full=full, tai=tai_text(rows), prio=PRIO.get((t, s), '3')))
# Xếp theo ưu tiên; ưu tiên 1 theo đúng thứ tự đo trong buổi.
ORDER = ['L1', 'L7', 'L8', 'L9', 'L10', 'L4', 'L2', 'L3', 'L5', 'L6', 'L11', 'L12']
blocks.sort(key=lambda b: ORDER.index(b['code']))
for d in (1, 2):
    blocks.append(dict(code=f'D{d}', t=None, rows=TRONG, prio='', tai='tự chọn'))

L = []
w = L.append
w('# Phiếu đặc tính một tấm PV\n')
w('In một bản cho mỗi tấm. Phiếu có đủ khối cho mọi ô điều kiện của [kế hoạch đo](../ke-hoach-do.md#4-ô-điều-kiện) '
  '(4 mức nhiệt độ × 3 mức nắng = 12 khối) và 2 khối dự phòng để đo lại; mỗi khối là một lượt. '
  'Cách đo xem [`../huong-dan-do.md`](../huong-dan-do.md), mục A và B. '
  'Số nhập vào `tam-<k>/<ngày>/`, mỗi lượt một cột trong `luot.csv`.\n')
w('**Tấm số:** ____  **Ngày:** ____/____/______  **Người đo:** ______________  **Nơi đo:** ______________\n')
w('**Đồng hồ V:** ______________  **Đồng hồ A:** ______________  **Nhiệt kế:** ☐ hồng ngoại ☐ đầu dò K\n')
w('**Kẹp V ở cực tấm:** ☐ đã kẹp (bắt buộc)  **Dây từ cực tấm tới tải:** ____ m (một chiều)\n')
w('---\n')
w('## 1. Kiểm tra không cần nắng (mục A)\n')
w('Có thể làm trong lúc chờ tấm nóng.\n')
w('**Số cell nối tiếp:** 12 (6 hàng × 2 nửa, xác định từ ảnh mặt trước; 9 tấm cùng loại). '
  'Nhìn lại trên tấm thật: ☐ đúng ☐ khác: ______\n')
w('**Diode bypass:** chưa lắp, sẽ lắp Schottky theo kế hoạch. '
  'Khi đã lắp: đỏ −, đen + đọc ______ V; đổi chiều que: ☐ OL ☐ khác ______\n')
w('**Ngoại quan:** ☐ bình thường ☐ kính nứt ☐ cell nứt, vỡ ☐ vết cháy nâu ☐ hộp nối lỏng ☐ dây dập. '
  'Soi kỹ đầu phải hàng trên cùng: ảnh mặt trước có một vệt nghi nứt ở đó.\n')
w('Ghi chú, số ảnh: ________________________________________________\n')
w('---\n')
w('## 2. Các lượt I–V (mục B)\n')
w('### Bảng khối\n')
w('Bảng và các khối bên dưới xếp theo ưu tiên, không theo số khối. Ưu tiên 1 là 4 lượt tối thiểu để khớp mô hình, '
  'xếp đúng thứ tự đo trong buổi: L1 mát (hệ số nhiệt), L7 nóng đủ tải (Rs, Rsh, n, I0), L8 và L9 lệch góc '
  '(quy luật theo nắng). Cột "Tải" ghi theo thứ tự đo; tải trong ngoặc là "nếu kịp". '
  'Đo xong khối nào thì ghi mã lượt vào cột cuối.\n')
w('| Khối | Nhiệt độ mặt sau | Nắng | Hướng | Tải | Ưu tiên | Mã lượt đã đo |')
w('|---|---|---|---|---|---|---|')
for b in blocks:
    if b['t']:
        w(f"| {b['code']} | {b['t']} ({b['trange']}) | {b['s']} | {b['huong']} | {b['tai']} | {b['prio']} | |")
    else:
        w(f"| {b['code']} | dự phòng | | | tự chọn | | |")
w('')
w('### Cách tạo điều kiện và thứ tự đo\n')
w('- **Mát:** để tấm trong bóng râm ít nhất 20 phút (hoặc đo trước 8:30), ra nắng là đo ngay. '
  'Mỗi lần ra nắng chỉ kịp một lượt; muốn đo khối mát khác thì cất lại vào bóng râm 20 phút.')
w('- **Ấm:** sau khối mát, phơi thêm 3–5 phút; hoặc đo lúc 8:30–9:30.')
w('- **Nóng:** phơi ít nhất 30 phút, trong 10:30–13:30. **Rất nóng:** như nóng, đặt trên nền nóng (sân bê tông, mái tôn), chỗ ít gió.')
w('- **Nắng:** mạnh là vuông góc mặt trời; vừa là lệch 45° (bóng bút dài bằng bút); yếu là lệch 65° (bóng bút dài khoảng 2 lần bút). '
  'Lệch góc đổi nắng ngay mà nhiệt độ tấm gần như giữ nguyên, nên ở cùng một nhiệt độ đo liền mạnh → vừa → yếu.\n')
w('Ô thật của lượt xếp theo nhiệt độ mặt sau và Isc đo được, không theo tên khối. Đo ra lệch ô cũng không sao, chỉ cần ghi đúng số; '
  'khối nào bị dùng cho ô khác thì gạch tên khối, ghi ô thật bên cạnh.\n')
w('**Thứ tự tải:** đo từ trên xuống. Ba tải đầu trải đều đường cong (một điểm áp thấp, một điểm quanh MPP, '
  'một điểm áp cao), nên lượt bị ngắt giữa chừng vẫn dùng được; các tải sau lấp vào giữa. '
  'Hàng "nếu kịp" chỉ đo khi đã xong các hàng trên và nắng còn ổn định.\n')
w('**Kiểm tra ngay hàng 1 và hàng 3:** hàng 1 phải cho V dưới 4 V, hàng 3 phải cho V trên 7 V (lệch 65°: trên 6,5 V). '
  'Không đạt thì thêm tải nhỏ hơn hoặc lớn hơn vào dòng trống cuối bảng, ghi cả mã và R. T11 là 15 Ω nối tiếp 10 Ω.\n')
w('Mỗi điểm đo đủ 4 số **Voc → Isc → V, I** liên tiếp trong khoảng 30 s. Cột "Isc sau" chỉ điền khi có mây trôi qua; '
  'cột "T mặt sau" điền nếu có người thứ hai.\n')

TABLE_HEAD = ('| Mã | R (Ω) | Giờ | Voc (V) | Isc (A) | V (V) | I (A) | Isc sau (A) | T mặt sau (°C) | Ghi chú |\n'
              '|---|---|---|---|---|---|---|---|---|---|')
for b in blocks:
    if b['t']:
        w(f"### {b['code']}. {b['t']}, nắng {b['s']} ({b['huong']})\n")
        w(f"**Mã lượt:** __________  **Giờ:** ____:____ → ____:____  **Góc nghiêng:** ____°  **Không khí:** ____ °C\n")
        w(f"**Trời:** ☐ quang ☐ mây mỏng ☐ mây trôi ☐ âm u  **Mặt sau:** đầu ____ °C, cuối ____ °C  **{b['since']}:** ____:____\n")
        if b['full']:
            w('**V tại tải** (lúc đang nối T1; mỗi tấm một lần, L7 đã đo thì L10 bỏ qua): ______ V\n')
    else:
        w(f"### {b['code']}. Dự phòng\n")
        w('**Khối thay cho:** ____  **Mã lượt:** __________  **Giờ:** ____:____ → ____:____  **Góc nghiêng:** ____°  **Không khí:** ____ °C\n')
        w('**Hướng:** ☐ vuông góc ☐ lệch 45° ☐ lệch 65°  **Trời:** ☐ quang ☐ mây mỏng ☐ mây trôi ☐ âm u  **Mặt sau:** đầu ____ °C, cuối ____ °C\n')
    w(TABLE_HEAD)
    for r in b['rows']:
        note = r[2] if len(r) > 2 else ''
        w(f"| {r[0]} | {r[1]} | | | | | | | | {note} |")
    w('')

w('---\n')
w('## 3. Kiểm tra trước khi cất tấm\n')
w('- ☐ 4 khối ưu tiên 1 (L1, L7, L8, L9) đã có số.')
w('- ☐ Lượt nào cũng có mã lượt, giờ, nhiệt độ mặt sau đầu và cuối, và đủ các hàng không ghi "nếu kịp".')
w('- ☐ Lượt nào cũng có điểm V dưới 4 V và điểm V trên 7 V (lệch 65°: trên 6,5 V).')
w('- ☐ Lượt mát: mặt sau lúc đầu dưới 40 °C.')
w('- ☐ Lượt vuông góc: Isc điểm đầu và điểm cuối lệch không quá 3 %.')
w('- ☐ Lượt nóng, nắng mạnh: P = V × I lớn nhất rơi vào T4–T6; V/I lớn hơn R khoảng 0,05–0,2 Ω; đã có V tại tải.')
w('- ☐ Lượt lệch 45°, 65°: Isc khoảng 70 % và 40 % Isc lúc vuông góc cùng nhiệt độ. Lệch nhiều cũng không sao, chỉ cần ghi đúng số.')
w('- ☐ Chụp ảnh phiếu, gửi nhóm.\n')
w('Thiếu khối ưu tiên 1 thì đo bù ngay khi tấm còn đúng điều kiện. Lỡ khối mát thì để buổi sau, đo trước 8:30.\n')
w('---\n')
w('## 4. Mẫu tin nhắn gửi số\n')
w('Phần đầu gửi một lần; mỗi lượt chép lại khối "Khối". Mỗi tải một dòng, theo thứ tự đã đo: mã tải, rồi '
  '**Voc, Isc, V, I**; có Isc sau hoặc nhiệt độ tại điểm thì ghi thêm ở cuối dòng.\n')
w('```')
w('Tấm:      Ngày:      Người đo:      Số cell:      Diode:')
w('Kẹp V ở cực tấm: có / không      Dây: ... m')
w('')
w('Khối (vd L7):      Mã lượt:      Giờ:   -')
w('Trời:      Không khí:      Mặt sau: đầu      cuối')
w('Hướng: vuông góc / lệch 45 / lệch 65      Góc nghiêng:      Bóng râm / phơi từ:')
w('V tại tải (chỉ L7 hoặc L10):')
w('T1:')
w('T5:')
w('T9:')
w('(các tải tiếp theo, mỗi tải một dòng)')
w('```')

out.write_text('\n'.join(L) + '\n', encoding='utf-8')
print(len(L), 'dòng,', len(blocks), 'khối')
