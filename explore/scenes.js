/* Interactive SVG Scenes for math-enthusiast — zero raw <text>, ExploreKit.fitText + mathPill + highlightGroup */
window.EXPLORE_SCENES = {};
(function () {
  const K = window.ExploreKit;

  window.EXPLORE_SCENES["overview"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Math Enthusiast \u2014 Map of Modern Mathematics (10 Chapters)" : "Math Enthusiast — Bản đồ Toán học Hiện đại (10 Chương)", L === "en" ? "Click any pillar with \u2197 to explore Open Problems, Classic Proofs, and Lean 4" : "Bấm vào từng trụ cột có dấu ↗ để khám phá Bài toán Mở, Chứng minh Kinh điển và Lean 4");
    const c1 = K.card(svg, 42, 100, 274, 476, {
      accent: "#7c3aed", badge: L === "en" ? "CH 01\u201302 \u00b7 06" : "CH 01–02 · 06",
      title: L === "en" ? "Open Problems & Fields" : "Bài toán Mở & Fields",
      sub: L === "en" ? "Riemann \u00b7 Kakeya \u00b7 Frontiers" : "Riemann · Kakeya · Biên giới",
      formula: "ζ(s) = 0 · dim_H(K) = n",
      targetId: "great-fields", go: go
    });
    K.block(svg, "complex-plane", 66, 204, 104, 92, { label: L === "en" ? "Zeta \u03b6(s)" : "Hàm Zeta ζ(s)", targetId: "great-fields", go: go });
    K.block(svg, "manifold-torus", 188, 204, 104, 92, { label: L === "en" ? "Sphere Packing" : "Đóng gói cầu", targetId: "great-fields", go: go });
    K.block(svg, "pde-heat-wave", 86, 338, 186, 112, { label: L === "en" ? "PDE Analysis" : "Giải tích PDE", targetId: "great-fields", go: go });
    const c2 = K.card(svg, 343, 100, 274, 476, {
      accent: "#2563eb", badge: L === "en" ? "CH 04\u201305 \u00b7 07" : "CH 04–05 · 07",
      title: L === "en" ? "Beauty & Proofs" : "Vẻ đẹp & Chứng minh",
      sub: L === "en" ? "Elliptic \u00b7 The Book \u00b7 Lab" : "Elliptic · The Book · Khám phá",
      formula: "y² ≡ x³ + ax + b (mod p)",
      targetId: "pure-proofs", go: go
    });
    K.block(svg, "modular-clock", 367, 204, 104, 92, { label: L === "en" ? "Quad Residues" : "Thặng dư bậc 2", targetId: "pure-proofs", go: go });
    K.block(svg, "stokes-boundary", 489, 204, 104, 92, { label: L === "en" ? "Geom & Topo" : "Hình học & Tôpô", targetId: "pure-proofs", go: go });
    K.block(svg, "graph-network", 387, 338, 186, 112, { label: L === "en" ? "Erd\u0151s Combinatorics" : "Tổ hợp Erdős", targetId: "pure-proofs", go: go });
    const c3 = K.card(svg, 644, 100, 274, 476, {
      accent: "#10b981", badge: L === "en" ? "CH 03 \u00b7 09\u201310" : "CH 03 · 09–10",
      title: L === "en" ? "Turing & Lean 4" : "Turing & Lean 4",
      sub: L === "en" ? "Apps \u00b7 Compute \u00b7 Formal" : "Ứng dụng · Tính toán · Formal",
      formula: "Prop ↔ Type · Proof ↔ Term",
      targetId: "tech-lean4", go: go
    });
    K.block(svg, "compiler-pipeline", 668, 204, 104, 92, { label: L === "en" ? "Lean 4 Kernel" : "Nhân Lean 4", targetId: "tech-lean4", go: go });
    K.block(svg, "lock-crypto", 790, 204, 104, 92, { label: L === "en" ? "Modern Crypto" : "Mật mã hiện đại", targetId: "tech-lean4", go: go });
    K.block(svg, "neural-net", 688, 338, 186, 112, { label: L === "en" ? "Math of AI" : "Toán của AI", targetId: "tech-lean4", go: go });
    K.connector(svg, 316, 338, 343, 338, { arrow: true, flow: true, color: "#64748b" });
    K.connector(svg, 617, 338, 644, 338, { arrow: true, flow: true, color: "#64748b" });
    const groups = [c1, c2, c3];
    const steps = [{"ch": "01", "title": {"vi": "Bài toán Mở & Fields", "en": "Open Problems & Fields"}, "desc": {"vi": "Khám phá Giả thuyết Riemann, tập Kakeya và các đột phá Huy chương Fields.", "en": "Explore the Riemann Hypothesis, Kakeya sets, and Fields Medal breakthroughs."}}, {"ch": "04", "title": {"vi": "Vẻ đẹp Chứng minh", "en": "Beautiful Proofs"}, "desc": {"vi": "Thặng dư bậc hai, đường cong elliptic và nghệ thuật tái dựng ý tưởng chứng minh.", "en": "Quadratic residues, elliptic curves, and reconstructing core proof ideas."}}, {"ch": "10", "title": {"vi": "Turing & Lean 4", "en": "Turing & Lean 4"}, "desc": {"vi": "Toán học công nghệ và kiểm chứng định lý bằng máy tính với Lean 4.", "en": "Mathematics powering technology and machine-checked proofs in Lean 4."}}];
    return { steps: steps, onStep: function (i) { K.highlightGroup(groups, i); } };
  };

  window.EXPLORE_SCENES["great-fields"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Great Problems, Fields Medal & Frontiers" : "Bài toán Lớn, Fields Medal & Biên giới Nghiên cứu", L === "en" ? "Questions shaping modern mathematics and the new tools they inspire" : "Những câu hỏi định hình toán học hiện đại và công cụ mới chúng tạo ra");
    const g1 = K.card(svg, 42, 106, 420, 368, {
      accent: "#7c3aed", badge: L === "en" ? "CHAPTER 01" : "CHƯƠNG 01",
      title: L === "en" ? "Millennium Problems" : "Bài toán Thiên niên kỷ",
      sub: L === "en" ? "Riemann \u00b7 P vs NP \u00b7 Navier\u2013Stokes" : "Riemann · P vs NP · Navier–Stokes",
      formula: "Re(s) = 1/2"
    });
    K.block(svg, "complex-plane", 162, 238, 180, 128, { label: L === "en" ? "Complex Plane" : "Mặt phẳng phức" });
    K.connector(svg, 462, 290, 498, 290, { arrow: true, flow: true, color: "#7c3aed" });
    const g2 = K.card(svg, 498, 106, 420, 368, {
      accent: "#ec4899", badge: L === "en" ? "CHAPTER 02" : "CHƯƠNG 02",
      title: L === "en" ? "Kakeya & Dimension \u2197" : "Tập Kakeya & Độ đo ↗",
      sub: L === "en" ? "Lebesgue vs Hausdorff" : "Lebesgue vs Hausdorff",
      formula: "dim_H(K) = n", targetId: "kakeya-dimension", go: go
    });
    K.block(svg, "vector-field", 618, 238, 180, 128, { label: L === "en" ? "All Directions" : "Mọi hướng kim", targetId: "kakeya-dimension", go: go });
    K.mathPill(svg, 480, 528, "ζ(s) = Σ n⁻ˢ  ·  μ(K) = 0 nhưng dim_H(K) = n", { accent: "#7c3aed" });
    const groups = [g1, g2];
    const steps = [{"ch": "01", "title": {"vi": "Bài toán Thiên niên kỷ", "en": "Millennium Problems"}, "desc": {"vi": "Phát biểu chính xác bài toán, chỉ ra rào cản cốt lõi và lý thuyết sinh ra quanh nó.", "en": "State the problem precisely, pinpoint why it resists attack, and map surrounding theories."}}, {"ch": "02", "title": {"vi": "Tập Kakeya 3D", "en": "3D Kakeya Sets"}, "desc": {"vi": "Bấm vào thẻ Tập Kakeya để phân biệt độ đo Lebesgue 0 với số chiều Hausdorff cực đại.", "en": "Click Kakeya Sets to compare zero Lebesgue measure with full Hausdorff dimension."}}];
    return { steps: steps, onStep: function (i) { K.highlightGroup(groups, i); } };
  };

  window.EXPLORE_SCENES["pure-proofs"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Pure Beauty & Famous Proofs" : "Vẻ đẹp Thuần khiết & Chứng minh Kinh điển", L === "en" ? "When one unexpected idea unites Number Theory, Geometry, and Probability" : "Khi một ý tưởng bất ngờ kết nối Số học, Hình học và Xác suất");
    const g1 = K.card(svg, 42, 106, 420, 368, {
      accent: "#2563eb", badge: L === "en" ? "CHAPTER 04" : "CHƯƠNG 04",
      title: L === "en" ? "Residues & Elliptic \u2197" : "Thặng dư & Elliptic ↗",
      sub: L === "en" ? "Legendre \u00b7 Hasse bound" : "Legendre · Chặn Hasse",
      formula: "|a_p| ≤ 2√p", targetId: "elliptic-residues", go: go
    });
    K.block(svg, "modular-clock", 162, 238, 180, 128, { label: L === "en" ? "Arithmetic mod p" : "Số học modulo p", targetId: "elliptic-residues", go: go });
    K.connector(svg, 462, 290, 498, 290, { arrow: true, flow: true, color: "#2563eb" });
    const g2 = K.card(svg, 498, 106, 420, 368, {
      accent: "#0ea5e9", badge: L === "en" ? "CH 05 & 07" : "CHƯƠNG 05 & 07",
      title: L === "en" ? "Proofs & Explorations" : "Chứng minh & Thực nghiệm",
      sub: L === "en" ? "The Book \u00b7 Counterexamples" : "The Book · Phản ví dụ",
      formula: "Thử nghiệm → Giả thuyết"
    });
    K.block(svg, "graph-network", 618, 238, 180, 128, { label: L === "en" ? "Discrete Structures" : "Cấu trúc rời rạc" });
    K.mathPill(svg, 480, 528, "#E(𝔽_p) = p + 1 + Σ (x³ + ax + b / p)", { accent: "#2563eb" });
    const groups = [g1, g2];
    const steps = [{"ch": "04", "title": {"vi": "Đường cong Elliptic", "en": "Elliptic Curves"}, "desc": {"vi": "Bấm vào thẻ Thặng dư & Elliptic để xem cách đếm điểm trên $\\mathbb{F}_p$.", "en": "Click Residues & Elliptic to see point counting over $\\mathbb{F}_p$."}}, {"ch": "05", "title": {"vi": "Chứng minh từ The Book", "en": "Proofs from The Book"}, "desc": {"vi": "Học cách tái dựng trực giác đằng sau các chứng minh kinh điển và tự thiết kế thí nghiệm toán.", "en": "Reconstruct the intuition behind famous proofs and run mathematical experiments."}}];
    return { steps: steps, onStep: function (i) { K.highlightGroup(groups, i); } };
  };

  window.EXPLORE_SCENES["tech-lean4"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Tech Math, Turing Award & Lean 4" : "Toán Công nghệ, Giải Turing & Lean 4", L === "en" ? "From algorithms and modern crypto to machine-checked Lean 4 proofs" : "Từ thuật toán, mật mã hiện đại đến kiểm chứng định lý tự động bằng Lean 4");
    const g1 = K.card(svg, 42, 106, 420, 368, {
      accent: "#0ea5e9", badge: L === "en" ? "CH 03 & 09" : "CHƯƠNG 03 & 09",
      title: L === "en" ? "Tech Math & Turing" : "Toán Công nghệ & Turing",
      sub: L === "en" ? "Crypto \u00b7 FFT \u00b7 Complexity" : "Mật mã · FFT · Độ phức tạp",
      formula: "O(n log n) · ECC"
    });
    K.block(svg, "lock-crypto", 162, 238, 180, 128, { label: L === "en" ? "Crypto & Algorithms" : "Mật mã & Thuật toán" });
    K.connector(svg, 462, 290, 498, 290, { arrow: true, flow: true, color: "#0ea5e9" });
    const g2 = K.card(svg, 498, 106, 420, 368, {
      accent: "#10b981", badge: L === "en" ? "CHAPTER 10" : "CHƯƠNG 10",
      title: L === "en" ? "Lean 4 Formal Proofs \u2197" : "Chứng minh Lean 4 ↗",
      sub: L === "en" ? "Curry\u2013Howard \u00b7 Mathlib" : "Curry–Howard · Mathlib",
      formula: "Prop ↔ Type", targetId: "lean4-formal", go: go
    });
    K.block(svg, "compiler-pipeline", 618, 238, 180, 128, { label: L === "en" ? "Formal Verification" : "Kiểm chứng hình thức", targetId: "lean4-formal", go: go });
    K.mathPill(svg, 480, 528, "theorem add_comm (a b : ℕ) : a + b = b + a", { accent: "#10b981" });
    const groups = [g1, g2];
    const steps = [{"ch": "09", "title": {"vi": "Toán học Tính toán", "en": "Computational Math"}, "desc": {"vi": "Khám phá các ý tưởng Giải Turing: độ phức tạp, thuật toán xác suất và mật mã khóa công khai.", "en": "Explore Turing Award ideas: complexity, randomized algorithms, and public-key crypto."}}, {"ch": "10", "title": {"vi": "Chứng minh Lean 4", "en": "Lean 4 Proofs"}, "desc": {"vi": "Bấm vào thẻ Lean 4 để xem quy trình dịch chứng minh giấy thành mã được nhân kiểm duyệt.", "en": "Click Lean 4 to see how paper proofs become kernel-checked code."}}];
    return { steps: steps, onStep: function (i) { K.highlightGroup(groups, i); } };
  };

  window.EXPLORE_SCENES["kakeya-dimension"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Kakeya Sets: Zero Measure yet Full Dimension" : "Tập Kakeya: Độ đo bằng 0 nhưng Số chiều cực đại", L === "en" ? "Three views dispelling the myth that zero volume implies lower dimension" : "Ba góc nhìn để gỡ bỏ ngộ nhận 'thể tích 0 nghĩa là chiều nhỏ'");
    const s1 = K.card(svg, 42, 112, 274, 346, {
      accent: "#7c3aed", badge: L === "en" ? "CONCEPT 1" : "KHÁI NIỆM 1",
      title: L === "en" ? "Rotating Needle" : "Quay kim 360°",
      sub: L === "en" ? "Unit segment every dir" : "Chứa đoạn đơn vị mọi hướng",
      formula: "∀u∈Sⁿ⁻¹, ∃x: x+[0,1]u⊂K"
    });
    K.block(svg, "vector-field", 89, 244, 180, 120, { label: L === "en" ? "Direction Field" : "Trường hướng" });
    K.connector(svg, 316, 285, 343, 285, { arrow: true, flow: true, color: "#7c3aed" });
    const s2 = K.card(svg, 343, 112, 274, 346, {
      accent: "#ec4899", badge: L === "en" ? "CONCEPT 2" : "KHÁI NIỆM 2",
      title: L === "en" ? "Besicovitch Overlap" : "Trượt chồng Besicovitch",
      sub: L === "en" ? "Crush Lebesgue measure\u21920" : "Nén độ đo Lebesgue về 0",
      formula: "μ_n(K) = 0"
    });
    K.block(svg, "integral-riemann", 390, 244, 180, 120, { label: L === "en" ? "Zero Measure" : "Độ đo Lebesgue 0" });
    K.connector(svg, 617, 285, 644, 285, { arrow: true, flow: true, color: "#ec4899" });
    const s3 = K.card(svg, 644, 112, 274, 346, {
      accent: "#2563eb", badge: L === "en" ? "CONCEPT 3" : "KHÁI NIỆM 3",
      title: L === "en" ? "Hausdorff Dimension" : "Chiều Hausdorff",
      sub: L === "en" ? "\u03b4-tube covering bound" : "Phủ bóng δ-ống cực đại",
      formula: "dim_H(K) = n"
    });
    K.block(svg, "manifold-torus", 691, 244, 180, 120, { label: L === "en" ? "Full Dimension n" : "Chiều đầy đủ n" });
    K.mathPill(svg, 480, 524, "μ_n(K) = 0  ∧  dim_H(K) = n  (Giả thuyết Kakeya)", { accent: "#ec4899" });
    const groups = [s1, s2, s3];
    const steps = [{"ch": "02", "title": {"vi": "Định nghĩa tập Kakeya", "en": "Kakeya Definition"}, "desc": {"vi": "Một tập $K\\subset\\mathbb{R}^n$ chứa ít nhất một đoạn thẳng độ dài 1 theo mọi hướng đơn vị.", "en": "A set $K\\subset\\mathbb{R}^n$ containing a unit line segment in every direction."}}, {"ch": "02", "title": {"vi": "Nghịch lý Besicovitch", "en": "Besicovitch Paradox"}, "desc": {"vi": "Bằng phép chia tam giác Perron, ta nén thể tích xuống nhỏ tùy ý mà vẫn giữ đủ mọi hướng.", "en": "Using Perron trees, volume shrinks arbitrarily close to $0$ while keeping all directions."}}, {"ch": "02", "title": {"vi": "Chiều Hausdorff vẫn bằng n", "en": "Full Hausdorff Dim"}, "desc": {"vi": "Dù $\\mu_n(K)=0$, tập Kakeya vẫn 'dày' về mặt số chiều Hausdorff ($\\dim_H(K)=n$).", "en": "Despite $\\mu_n(K)=0$, Kakeya sets remain maximally 'thick' in Hausdorff dimension."}}];
    return { steps: steps, onStep: function (i) { K.highlightGroup(groups, i); } };
  };

  window.EXPLORE_SCENES["elliptic-residues"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Quadratic Residues & Elliptic Point Counting" : "Thặng dư bậc hai & Đếm điểm Đường cong Elliptic", L === "en" ? "From Legendre sums to Hasse's bound $|#E(\\mathbb{F}_p)-(p+1)| \\le 2\\sqrt{p}$" : "Từ tổng ký hiệu Legendre đến định lý Hasse $|#E(\\mathbb{F}_p)-(p+1)| \\le 2\\sqrt{p}$");
    const s1 = K.card(svg, 42, 112, 274, 346, {
      accent: "#2563eb", badge: L === "en" ? "STEP 1" : "BƯỚC 1",
      title: L === "en" ? "Legendre Symbol" : "Ký hiệu Legendre",
      sub: L === "en" ? "Square test mod p" : "Kiểm tra số chính phương mod p",
      formula: "(a/p) ∈ {-1, 0, +1}"
    });
    K.block(svg, "modular-clock", 89, 244, 180, 120, { label: L === "en" ? "Finite Field \ud835\udd3d_p" : "Trường hữu hạn 𝔽_p" });
    K.connector(svg, 316, 285, 343, 285, { arrow: true, flow: true, color: "#2563eb" });
    const s2 = K.card(svg, 343, 112, 274, 346, {
      accent: "#7c3aed", badge: L === "en" ? "STEP 2" : "BƯỚC 2",
      title: L === "en" ? "Points on E(\ud835\udd3d_p)" : "Điểm trên E(𝔽_p)",
      sub: L === "en" ? "Sum 1+(f(x)/p) over x" : "Cộng 1+(f(x)/p) theo mọi x",
      formula: "y² ≡ x³+ax+b (mod p)"
    });
    K.block(svg, "complex-plane", 390, 244, 180, 120, { label: L === "en" ? "Elliptic Group" : "Nhóm điểm Elliptic" });
    K.connector(svg, 617, 285, 644, 285, { arrow: true, flow: true, color: "#7c3aed" });
    const s3 = K.card(svg, 644, 112, 274, 346, {
      accent: "#10b981", badge: L === "en" ? "STEP 3" : "BƯỚC 3",
      title: L === "en" ? "Hasse Bound" : "Chặn Hasse",
      sub: L === "en" ? "\u221ap cancellation" : "Dao động căn bậc hai √p",
      formula: "|a_p| ≤ 2√p"
    });
    K.block(svg, "bell-curve", 691, 244, 180, 120, { label: L === "en" ? "Sato\u2013Tate Law" : "Phân bố Sato–Tate" });
    K.mathPill(svg, 480, 524, "#E(𝔽_p) = p + 1 + Σ (x³+ax+b / p)  ·  |a_p| ≤ 2√p", { accent: "#2563eb" });
    const groups = [s1, s2, s3];
    const steps = [{"ch": "04", "title": {"vi": "Thặng dư bậc hai", "en": "Quadratic Residues"}, "desc": {"vi": "Với mỗi $x\\in\\mathbb{F}_p$, phương trình $y^2\\equiv f(x)\\pmod p$ có $1+\\left(\\frac{f(x)}{p}\\right)$ nghiệm.", "en": "For each $x\\in\\mathbb{F}_p$, $y^2\\equiv f(x)\\pmod p$ has $1+\\left(\\frac{f(x)}{p}\\right)$ solutions."}}, {"ch": "04", "title": {"vi": "Tổng ký hiệu Legendre", "en": "Character Sum"}, "desc": {"vi": "Cộng trên toàn bộ $\\mathbb{F}_p$ cùng điểm vô cực $\\mathcal{O}$ cho công thức đếm điểm chính xác.", "en": "Summing over $\\mathbb{F}_p$ plus the point at infinity $\\mathcal{O}$ gives the exact count."}}, {"ch": "04", "title": {"vi": "Chặn Hasse & Sato–Tate", "en": "Hasse & Sato–Tate"}, "desc": {"vi": "Độ lệch $a_p = p+1-\\#E(\\mathbb{F}_p)$ luôn nằm trong $[-2\\sqrt{p}, 2\\sqrt{p}]$.", "en": "The trace $a_p = p+1-\\#E(\\mathbb{F}_p)$ always stays inside $[-2\\sqrt{p}, 2\\sqrt{p}]$."}}];
    return { steps: steps, onStep: function (i) { K.highlightGroup(groups, i); } };
  };

  window.EXPLORE_SCENES["lean4-formal"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Formal Proof Pipeline in Lean 4" : "Quy trình Chứng minh Hình thức trong Lean 4", L === "en" ? "From mathematical statement to zero-gap kernel certification" : "Từ phát biểu định lý toán học đến xác nhận 0 lỗi của nhân kiểm kiểu");
    const s1 = K.card(svg, 42, 112, 274, 346, {
      accent: "#0ea5e9", badge: L === "en" ? "STEP 1" : "BƯỚC 1",
      title: L === "en" ? "Type Statement" : "Phát biểu Kiểu",
      sub: L === "en" ? "Curry\u2013Howard: Prop \u2194 Type" : "Curry–Howard: Prop ↔ Type",
      formula: "theorem T : P → Q"
    });
    K.block(svg, "venn-sets", 89, 244, 180, 120, { label: L === "en" ? "Dependent Type" : "Kiểu phụ thuộc" });
    K.connector(svg, 316, 285, 343, 285, { arrow: true, flow: true, color: "#0ea5e9" });
    const s2 = K.card(svg, 343, 112, 274, 346, {
      accent: "#10b981", badge: L === "en" ? "STEP 2" : "BƯỚC 2",
      title: L === "en" ? "Tactic Script" : "Chiến thuật Tactics",
      sub: L === "en" ? "intro \u00b7 rw \u00b7 simp \u00b7 linarith" : "intro · rw · simp · linarith",
      formula: "by intro h; simp [h]"
    });
    K.block(svg, "binary-tree", 390, 244, 180, 120, { label: L === "en" ? "Goal Tree" : "Cây mục tiêu" });
    K.connector(svg, 617, 285, 644, 285, { arrow: true, flow: true, color: "#10b981" });
    const s3 = K.card(svg, 644, 112, 274, 346, {
      accent: "#6366f1", badge: L === "en" ? "STEP 3" : "BƯỚC 3",
      title: L === "en" ? "Kernel Check" : "Nhân Kernel duyệt",
      sub: L === "en" ? "Verified with 0 sorry" : "Kiểm tra không còn sorry",
      formula: "✓ No goals left"
    });
    K.block(svg, "compiler-pipeline", 691, 244, 180, 120, { label: L === "en" ? "Kernel Certified" : "Kernel xác nhận" });
    K.mathPill(svg, 480, 524, "Spec (Type)  →  Tactics (Goal Reduction)  →  Kernel OK", { accent: "#10b981" });
    const groups = [s1, s2, s3];
    const steps = [{"ch": "10", "title": {"vi": "Mã hóa mệnh đề", "en": "Encode Theorem"}, "desc": {"vi": "Viết chính xác giả thiết và kết luận bằng kiểu phụ thuộc trong Lean 4.", "en": "Encode hypotheses and conclusion precisely as a dependent type."}}, {"ch": "10", "title": {"vi": "Thu gọn bằng Tactic", "en": "Tactic Reduction"}, "desc": {"vi": "Tương tác với Infoview để biến đổi mục tiêu cho đến khi đóng mọi nhánh.", "en": "Interact with the Infoview to transform goals until every branch closes."}}, {"ch": "10", "title": {"vi": "Nhân Kernel xác nhận", "en": "Kernel Verification"}, "desc": {"vi": "Trình kiểm kiểu độc lập xác minh term chứng minh hoàn toàn hợp lệ, không còn lỗ hổng.", "en": "The minimal trusted kernel validates the proof term with zero logical gaps."}}];
    return { steps: steps, onStep: function (i) { K.highlightGroup(groups, i); } };
  };

  if (window.CourseExplorer && typeof window.CourseExplorer.init === "function") {
    window.CourseExplorer.init(window.EXPLORE_CONFIG || {});
  }
})();
