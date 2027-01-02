---
layout: post
title: "Hopcroft, Tarjan và Thuật toán Đồ thị (Turing 1986)"
chapter: '09'
order: 10
lang: vi
categories:
- chapter09
---
Đầu thập niên 1970, khi bảng mạch điện tử bắt đầu chứa hàng nghìn linh kiện nối dây chằng chịt, các kỹ sư đau đầu trước một bài toán hình học–tổ hợp quan trọng: *làm sao kiểm tra thật nhanh xem một sơ đồ mạch có vẽ được lên mặt phẳng mà không có hai sợi dây nào cắt nhau hay không?* Ai cũng biết định lý Kuratowski cấm $$K_5$$ và $$K_{3,3}$$, nhưng đi dò tìm các đồ thị con ấy tốn thời gian $$O(n^6)$$, hoàn toàn vô dụng cho mạch thật. Thế rồi hai nhà khoa học **John E. Hopcroft** và **Robert E. Tarjan** xuất hiện và tung ra một thuật toán rất gọn: chỉ cần **một lượt duyệt sâu (DFS)** khéo léo, ta kiểm tra được tính phẳng trong thời gian tuyến tính **$$O(n)$$**, nhanh gần bằng đúng thời gian đọc dữ liệu vào máy.

Nhận **Giải A.M. Turing năm 1986** với lời trích dẫn:

> “for fundamental achievements in the design and analysis of algorithms and data structures.”  
> — [ACM Turing Award](https://amturing.acm.org/)

Nếu Cook–Karp cho ta thấy bức tường của những bài toán NP-đầy đủ, thì Hopcroft–Tarjan mở đường rực rỡ ở phía ngược lại: những bài toán cấu trúc đồ thị có thể giải **rất hiệu quả và gần như tức thời**. Chỉ bằng việc gắn thêm vài con số phụ vào DFS (thời điểm thăm, giá trị `low-link`, ngăn xếp), Tarjan tìm ra thành phần liên thông mạnh (SCC), cầu và khớp trong $$O(n+m)$$, rồi cùng phân tích **khấu hao (amortized)** chứng minh cấu trúc Union–Find chạy gần như hằng số $$O(\alpha(n))$$. Liên kết: [đồ thị & mạng]({{ site.baseurl }}/contents/vi/chapter03/03_06_Graph_Theory_Networks/) và [độ phức tạp]({{ site.baseurl }}/contents/vi/chapter06/06_07_Complexity_Theory/).

---

## 1. Vì sao Turing 1986 là giải “thuật toán”

Giữa thập niên 1970–80, CS lý thuyết tách rõ hai cực: **NP-đầy đủ** (ta không kỳ vọng thuật toán thời gian đa thức tổng quát) và **thuật toán đa thức tinh xảo** (ta *có* thuật toán thời gian đa thức, và có thể gần tuyến tính). Hopcroft–Tarjan đứng cực thứ hai với chuẩn chứng minh thời gian chạy và tính đúng đắn sắt đá. Citation không nói “một app”; nói **design and analysis**, phương pháp.

Tuyển tập này cần cả hai cực. [P vs NP]({{ site.baseurl }}/contents/vi/chapter01/01_03_P_vs_NP/) giải thích tường; Hopcroft–Tarjan giải thích **cửa sổ ánh sáng** nơi đồ thị chịu thuật toán đẹp. Thực hành phần mềm (compiler, mạng, GIS, verification) sống nhờ cửa sổ đó nhiều hơn nhờ slogan NP.

---

## 2. DFS nâng cao: không chỉ “thăm đỉnh”

### Cạnh và thời gian

Chạy DFS trên đồ thị có hướng, gán $$d[v]$$ (discovery) và $$f[v]$$ (finish). Phân loại cạnh:

- **Tree edges** (cạnh cây): thuộc rừng DFS.  
- **Back edges** (cạnh ngược): đi tới tổ tiên; chứng tỏ chu trình.  
- **Forward / cross** (cạnh xuôi / cạnh chéo): tinh chỉnh theo intervals $$[d,f]$$.

Định lý parenthesis: các interval $$[d[v],f[v]]$$ hoặc lồng nhau hoặc rời. Đây là **cấu trúc thứ tự toàn cục** miễn phí từ một lần duyệt $$O(n+m)$$.

### Low-link và cầu/khớp

Trên vô hướng, $$\mathrm{low}[v]$$ theo dõi discovery nhỏ nhất chạm được từ subtree $$v$$ qua tối đa một back edge. So sánh $$\mathrm{low}$$ với $$d$$ của cha cho phép nhận diện:

- **Cầu:** cạnh cây $$(u,v)$$ mà subtree của $$v$$ không có đường vòng ngược lên $$u$$ hay tổ tiên của $$u$$ (tức $$\mathrm{low}[v] > d[u]$$).  
- **Khớp:** đỉnh mà việc xóa làm tăng số thành phần liên thông, đặc trưng bằng việc có ít nhất một con $$v$$ thỏa $$\mathrm{low}[v] \ge d[u]$$ (riêng gốc cây DFS là khớp khi nó có từ 2 con trở lên).

Công thức không cần thuộc máy; cần thuộc **ý**: DFS + một vài số nguyên phụ = chứng nhận cấu trúc cắt.

---

## 3. Thành phần liên thông mạnh (SCC)

Đồ thị có hướng phân hoạch thành SCC: trong mỗi khối, mọi cặp đỉnh tới được nhau; đồ thị co các khối thành DAG. **Thuật toán SCC của Tarjan** dùng một DFS, ngăn xếp các đỉnh “đang mở”, và low-link để lấy ra đúng một SCC khi root của component finish (đúng lúc $$\mathrm{low}[u] = d[u]$$). **Kosaraju**: hai DFS (một trên đồ thị ngược) cũng $$O(n+m)$$, dễ dạy hơn, hằng số khác.

### Ví dụ làm từng bước: Tự chạy thuật toán Tarjan tìm SCC trên đồ thị 4 đỉnh

Xét đồ thị có hướng 4 đỉnh $$\{1, 2, 3, 4\}$$ gồm 4 cung: $$1\to 2,\ 2\to 3,\ 3\to 1$$ (tạo vòng khép kín) và $$3\to 4$$ (ngõ cụt). Bắt đầu DFS từ đỉnh `1`:

| Bước | Hành động DFS | `(disc, low)` cập nhật | Ngăn xếp | Kết quả SCC |
|---|---|---|---|---|
| 1 | Thăm `1` → đi sang `2` → đi sang `3` | `1:(1,1)`, `2:(2,2)`, `3:(3,3)` | `[1, 2, 3]` | — |
| 2 | Từ `3` gặp cung ngược $$3\to 1$$ (`1` đang trên ngăn xếp) | `low[3] = min(3, disc[1]) = 1` | `[1, 2, 3]` | — |
| 3 | Từ `3` đi sang `4`; `4` không có cung ra và `low[4]==disc[4]==4` | `4:(4,4)` | `[1, 2, 3]` (lấy `4` ra) | **SCC #1: `{4}`** |
| 4 | Quay lui `3→2→1`: truyền `low=1` lên `2` và `1`; tại `1` có `low[1]==disc[1]==1` | `2:(2,1)`, `1:(1,1)` | `[]` (lấy `3,2,1` ra) | **SCC #2: `{1, 2, 3}`** |

Chỉ trong đúng **1 lượt duyệt** qua 4 đỉnh và 4 cung ($$O(n+m)$$), thuật toán tách gọn toàn bộ đồ thị thành 2 SCC và trả về luôn theo thứ tự topo ngược.

### Giải thích: Vì sao Phân tích khấu hao chứng minh được Union–Find gần như $$O(1)$$?

1. **Tách chi phí từng bước khỏi chi phí cả chuỗi:** một lần `Find(x)` đi qua nhánh dài có thể tốn nhiều bước, nhưng chính lúc nó chạy qua, **nén đường dẫn (path compression)** gắn trực tiếp mọi nút trên đường đó vào gốc, làm cho *tất cả các lần gọi sau đó* trở nên siêu rẻ.
2. **Dùng hàm thế năng $$\Phi$$ như một "tài khoản tiết kiệm":** định nghĩa chi phí khấu hao $$\hat{c}_i = c_i + \Phi(D_i) - \Phi(D_{i-1})$$. Thao tác rẻ làm tăng nhẹ $$\Phi$$ (gửi tiền tiết kiệm); thao tác nén đường dẫn đắt làm giảm mạnh $$\Phi$$ (rút tiền tiết kiệm ra bù).
3. **Chặn tổng chi phí trên chuỗi xấu nhất:** cộng dồn $$m$$ bước, các số hạng $$\Phi$$ triệt tiêu nhau (telescoping), nên $$\sum c_i \le \sum \hat{c}_i$$ đúng cho **mọi chuỗi thao tác ác ý nhất** (không cần giả định dữ liệu ngẫu nhiên).
4. **Hàm ngược Ackermann $$\alpha(n)$$ xuất hiện tự nhiên:** kết hợp *union by rank* và *path compression*, Tarjan chứng minh tổng chi phí là $$O(m\,\alpha(n))$$ với $$\alpha(n) \le 4$$ cho mọi $$n$$ thực tế trong vũ trụ.

**Kiểm tra nhanh.** *Amortized* là bảo đảm **trường hợp xấu nhất trên cả chuỗi thao tác**, tuyệt đối không phải "trung bình trên đầu vào ngẫu nhiên" (trường hợp trung bình).

Vì sao SCC quan trọng trong toán–CS:

- Mọi path queries “tồn tại đường” giảm về reachability trên DAG của SCC.  
- Model checking, dependency analysis, game graphs dùng SCC như preprocess.  
- Đây là ví dụ **cấu trúc toàn cục từ duyệt địa phương**, họ hàng tinh thần với [Euler Königsberg]({{ site.baseurl }}/contents/vi/chapter05/05_05_Euler_Konigsberg/): topology tổ hợp + thuật toán.

---

### Video ngắn: Thuật toán Tarjan tìm thành phần liên thông mạnh trong O(n + m)

<div class="reel-video" style="text-align:center;margin:1.5rem 0;">
<video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/tarjan-scc_vi.mp4"></video>
</div>

Video dài khoảng 1 phút 56 giây (có thuyết minh tiếng Việt): định nghĩa SCC và quy tắc cập nhật (disc, low), theo dõi từng bước DFS và ngăn xếp trên đồ thị 6 đỉnh, bẫy kiểm tra on_stack[v] và đồ thị DAG rút gọn.

<div class="interactive-demo" markdown="1">
<div data-demo="tarjan-explainer" data-preset="sixNode" data-lang="vi"></div>
</div>
<script src="{{ '/public/js/explainers/tarjan-explainer.js' | relative_url }}"></script>

## 4. Planarity: phẳng hóa như bài toán tuyến tính

### Câu hỏi

Cho đồ thị đơn $$G=(V,E)$$, $$\lvert V\rvert=n$$, có nhúng mặt phẳng không cắt cạnh? Kuratowski/Wagner cho đặc trưng cấm $$K_5,K_{3,3}$$ minors, đẹp lý thuyết nhưng naive search minor không phải thuật toán tuyến tính hiển nhiên.

### Hopcroft–Tarjan planarity

Họ cho thuật toán **$$O(n)$$** kiểm tra planarity (và có thể dựng nhúng), dựa DFS và quản lý trật tự cạnh quanh đỉnh, kỹ thuật “paths và conflicts” cổ điển. Thông điệp sâu:

> **Tính chất tôpô tổ hợp “phẳng” có chứng nhận thuật toán gần đọc đầu vào.**

So với tô màu 4 sắc (chứng minh phức tạp, thuật toán poly nhưng khác câu chuyện) hay isomorphism đồ thị (lịch sử dài), planarity là chiến thắng **cấu trúc ⇒ tốc độ**. GIS, VLSI, vẽ đồ thị thừa hưởng.

### Trực giác tại sao $$O(n)$$ khả dĩ

Đồ thị phẳng đơn có $$m\le 3n-6$$ ($$n\ge 3$$) bởi Euler. Đầu vào đã thưa; thuật toán tận dụng thứ tự DFS để không trả giá $$n^2$$ so khớp. Thưa + thứ tự = ta có thời gian chạy tốt.

---

## 5. Union–find và amortized analysis

### Bài toán

Quản lý phân hoạch động: $$\mathrm{Find}(x)$$ trả đại diện lớp; $$\mathrm{Union}(x,y)$$ gộp lớp. Ứng dụng: Kruskal MST, processing equivalence, dynamic connectivity thô.

### Rank + path compression

Union by rank (hoặc size) giữ cây nông; path compression làm phẳng đường Find. Phân tích **amortized**: chuỗi $$m$$ thao tác trên $$n$$ phần tử tốn $$O(m\,\alpha(n))$$ với $$\alpha$$ ngược Ackermann, thực tế $$\alpha(n)\le 4$$ cho $$n$$ vũ trụ. Đây không phải “trung bình ngẫu nhiên đầu vào”; amortized là **kế toán chi phí** trên chuỗi thao tác trong trường hợp xấu nhất.

Tarjan là tên gắn với phân tích tinh và nhiều cấu trúc (cũng gồm công trình về offline LCA, dominators, …). Văn hóa **potential method** trong sách CLRS mang dấu ấn dòng này.

### Fibonacci heaps (văn hóa)

Decrease-key amortized rẻ nuôi Dijkstra $$O(m+n\log n)$$ cổ điển với heap phù hợp, câu chuyện “cấu trúc dữ liệu tinh chỉnh hằng số và term log”. Dù thực hành hay dùng binary heap, *ý tưởng amortized* vẫn là di sản.

---

## 6. Hopcroft: automata, matching, chuẩn phân tích

Ngoài planarity và algorithms chung, Hopcroft nổi với:

- **Minimization DFA** Hopcroft: phân hoạch refine $$O(n\log n)$$, algorithmic automata theory.  
- **Matching** và thuật toán đồ thị hai phía (văn hóa Hopcroft–Karp $$O(E\sqrt{V})$$ cho bipartite matching).  
- Sách và chuẩn sư phạm: thuật toán không chỉ code mà **chứng minh bất biến và thời gian chạy**.

Matching hai phía nối [tối ưu]({{ site.baseurl }}/contents/vi/chapter03/03_07_Optimization_Operations_AI/) và lý thuyết đồ thị: luồng, dual, chứng nhận tối ưu. Turing 1986 là giải cho *phong cách* đó lan tỏa.

---

## 7. Khấu hao khác trường hợp trung bình; trực tuyến khác ngoại tuyến

| Khái niệm | Nghĩa |
|-----------|--------|
| Trường hợp xấu nhất của một thao tác | Có thể đắt (Find nén cả chuỗi) |
| Amortized | Trung bình chi phí trên *chuỗi* adversarial |
| Trường hợp trung bình | Kỳ vọng trên phân phối đầu vào ngẫu nhiên |
| Ngẫu nhiên | Thuật toán tự gieo đồng xu |

Nhầm phân tích khấu hao với trường hợp trung bình là lỗi phổ biến. Path compression *đắt đơn lẻ* vẫn *rẻ amortized*. Đây là toán kế toán, họ hàng potential trong vật lý nhiều hơn họ hàng Monte Carlo.

---

## 8. Đồ thị thuật toán sau Hopcroft–Tarjan

Di sản mở rộng (không gán nhầm mọi thứ cho hai ông):

- **Min-cut / max-flow** hiện đại (push-relabel, Dinic, lát cắt vô hướng ngẫu nhiên gần tuyến tính…).  
- **Dynamic graphs** fully dynamic connectivity, vẫn nghiên cứu sôi.  
- **Fine-grained** APSP, diameter, chặn dưới có điều kiện trong P; xem [chủ đề hiện đại]({{ site.baseurl }}/contents/vi/chapter09/09_14_Modern_Themes/).  
- **Spectral và random walks**, cầu [expander / Wigderson]({{ site.baseurl }}/contents/vi/chapter09/09_13_Wigderson_Complexity/).

Hopcroft–Tarjan cho chuẩn: trước khi khẳng định “AI giải đồ thị”, hãy hỏi đã có thuật toán cấu trúc $$O(n+m)$$ chưa, hay đang heuristic trên thể hiện NP-khó.

### Topological order và DAG sau SCC

Co mỗi SCC thành một đỉnh: đồ thị kết quả là DAG. Trên DAG, DFS finish times cho **topological order**; scheduling, dependency install, build systems dựa vào đó. Quy trình điển hình: (1) SCC; (2) co; (3) topo sort; (4) DP trên thứ tự. Đây là mẫu “cấu trúc toàn cục → thuật toán tuyến tính theo $$n+m$$” lặp đi lặp lại trong systems.

### Correctness culture

Các bài báo thời Hopcroft–Tarjan luôn nêu bất biến rất rõ: ngăn xếp chứa những đỉnh nào, giá trị *low* thỏa bất biến gì khi lấy phần tử ra. Khi cài đặt thuật toán đồ thị bị lỗi, nguyên nhân thường là **phá vỡ bất biến** chứ không do “big-O sai”. Khi học thuật toán, nên luyện thói quen: nêu bất biến vòng lặp trong một câu trước khi tối ưu micro.

---

## 9. Nhầm lẫn thường gặp

| Tuyên bố | Chỉnh |
|----------|--------|
| “DFS chỉ để in thứ tự thăm.” | Còn SCC, cầu, planarity scaffold, topological trên DAG… |
| “Planarity NP-khó.” | Kiểm tra planarity ∈ P; thậm chí tuyến tính. |
| “Amortized = trung bình random.” | Kế toán trên chuỗi thao tác trong trường hợp xấu nhất. |
| “Union–find $$O(1)$$ thật sự.” | $$O(\alpha(n))$$ amortized—thực tế hằng nhưng lý thuyết tinh. |
| “Thuật toán đồ thị = ML trên graph.” | Graph ML khác dòng combinatorial algorithms cổ điển. |
| “Turing 1986 giải P vs NP.” | Không; vinh danh design & analysis hiệu quả. |

---

## Video và tài liệu

Các video gợi ý nằm ở phần *Video tham khảo* cuối bài. Hãy dùng video để làm quen với bối cảnh, không dùng thay cho chứng minh.

## Tài liệu tham khảo trực tuyến

1. Trang giải Turing của Hopcroft — https://amturing.acm.org/award_winners/hopcroft_1053917.cfm  
2. Trang giải Turing của Tarjan — https://amturing.acm.org/award_winners/tarjan_1092048.cfm  
3. Wikipedia — John Hopcroft — https://en.wikipedia.org/wiki/John_Hopcroft  
4. Wikipedia — Robert Tarjan — https://en.wikipedia.org/wiki/Robert_Tarjan  
5. Wikipedia — Hopcroft–Tarjan algorithm (planarity) — https://en.wikipedia.org/wiki/Hopcroft%E2%80%93Tarjan_planarity_test  
6. Wikipedia — Depth-first search — https://en.wikipedia.org/wiki/Depth-first_search  
7. Wikipedia — Union–find / disjoint set (Tarjan) — https://en.wikipedia.org/wiki/Disjoint-set_data_structure  
8. Sách về automata của Hopcroft–Ullman — https://en.wikipedia.org/wiki/Introduction_to_Automata_Theory,_Languages,_and_Computation  

1. ACM Turing Award — Hopcroft & Tarjan (1986).  
2. Cormen, Leiserson, Rivest, Stein — *Introduction to Algorithms* (DFS, SCC, union–find, amortized).  
3. Hopcroft & Tarjan — planarity testing papers; Tarjan SCC.  
4. Ahuja, Magnanti, Orlin — *Network Flows* (bối cảnh matching/flow).  
5. Bài liên quan: [đồ thị]({{ site.baseurl }}/contents/vi/chapter03/03_06_Graph_Theory_Networks/); [Euler]({{ site.baseurl }}/contents/vi/chapter05/05_05_Euler_Konigsberg/); [độ phức tạp]({{ site.baseurl }}/contents/vi/chapter06/06_07_Complexity_Theory/); [Modern Themes]({{ site.baseurl }}/contents/vi/chapter09/09_14_Modern_Themes/).

---

## Video tham khảo

- **Xem trước** — [5.2 Articulation Point and Biconnected Components](https://www.youtube.com/watch?v=jFZsDDB0-vo) — Abdul Bari, tiếng Anh. Xem trước để làm quen với chủ đề.
- [Lecture: Robert Endre Tarjan &#124; September 19](https://www.youtube.com/watch?v=7vpTTH1_OCo) — Heidelberg Laureate Forum, tiếng Anh. Xem sau khi đã nắm ý chính.
- [Robert Tarjan: My Life with Data Structures #ICBS2025](https://www.youtube.com/watch?v=Iw486e6YKFo) — BIMSA, tiếng Anh. Cách tiếp cận bổ sung.
