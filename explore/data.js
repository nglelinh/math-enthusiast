/* Bilingual Course Explorer Data for math-enthusiast */
window.EXPLORE_CHAPTERS = {
  "01": {
    "vi": "Những Bài toán Lớn của Toán học",
    "en": "Great Problems in Mathematics"
  },
  "02": {
    "vi": "Huy chương Fields & Toán học Hiện đại",
    "en": "Fields Medal & Modern Mathematics"
  },
  "03": {
    "vi": "Toán học trong Thế giới Thực",
    "en": "Mathematics in the World"
  },
  "04": {
    "vi": "Vẻ đẹp Thuần khiết của Toán học",
    "en": "Beautiful Mathematics"
  },
  "05": {
    "vi": "Toán học qua các Chứng minh Kinh điển",
    "en": "Mathematics Through Famous Proofs"
  },
  "06": {
    "vi": "Toán học của Tương lai",
    "en": "Mathematics of the Future"
  },
  "07": {
    "vi": "Khám phá & Thí nghiệm Toán học",
    "en": "Mathematical Explorations"
  },
  "09": {
    "vi": "Giải Turing & Toán học Tính toán",
    "en": "Turing Award & Computational Mathematics"
  },
  "10": {
    "vi": "Chứng minh Hình thức với Lean 4",
    "en": "Formal Proofs with Lean 4"
  }
};

window.EXPLORE_NODES = {
  "overview": {
    "id": "overview",
    "level": 1,
    "parent": null,
    "scene": "overview",
    "children": [
      "great-fields",
      "pure-proofs",
      "tech-lean4"
    ],
    "rel": [],
    "chapters": [
      "01",
      "02",
      "03",
      "04",
      "05",
      "09",
      "10"
    ],
    "title": {
      "vi": "Bản đồ Toán học Hiện đại — Math Enthusiast",
      "en": "Map of Modern Mathematics — Math Enthusiast"
    },
    "lead": {
      "vi": "Hành trình 10 chương qua các bài toán mở vĩ đại, ý tưởng tầm Huy chương Fields, vẻ đẹp chứng minh kinh điển và chứng minh máy tính Lean 4.",
      "en": "A 10-chapter seminar map through great open problems, Fields Medal breakthroughs, iconic proofs, and Lean 4 formal verification."
    },
    "what": {
      "vi": "Khóa học tổ chức toán học theo câu hỏi và khám phá thay vì phân môn khô cứng: từ Giả thuyết Riemann, Kakeya, đường cong elliptic đến giải Turing và Lean 4.",
      "en": "Organizes modern mathematics around discoveries: Riemann Hypothesis, Kakeya sets, elliptic curves, Turing breakthroughs, and Lean 4."
    },
    "how": {
      "vi": "Bấm vào từng trụ cột có dấu ↗ để khám phá các chủ đề flagship kèm minh họa Manim và mã chứng minh hình thức.",
      "en": "Click any pillar with ↗ to dive into flagship essays, Manim visualizations, and formal proof workflows."
    },
    "why": {
      "vi": "Giúp người yêu toán nhìn thấy bức tranh sống động của nghiên cứu toán học thế kỷ 21 mà chỉ cần nền tảng giải tích đại học năm nhất.",
      "en": "Opens a vivid window into 21st-century mathematical research with only first-year university calculus as prerequisite."
    },
    "specs": [
      [
        {
          "vi": "Cấu trúc",
          "en": "Structure"
        },
        {
          "vi": "10 chương song ngữ VI–EN (Seminar đại học)",
          "en": "10 bilingual VI–EN chapters (Undergraduate seminar)"
        }
      ],
      [
        {
          "vi": "Chủ đề nổi bật",
          "en": "Flagships"
        },
        {
          "vi": "Riemann $\\zeta(s)$, Kakeya, Elliptic Curves, P vs NP, Lean 4",
          "en": "Riemann $\\zeta(s)$, Kakeya, Elliptic Curves, P vs NP, Lean 4"
        }
      ],
      [
        {
          "vi": "Đa phương tiện",
          "en": "Media"
        },
        {
          "vi": "Video Manim + mã kiểm chứng Lean 4 trực tiếp",
          "en": "Manim explainer reels + verified Lean 4 proof code"
        }
      ]
    ],
    "fact": {
      "vi": "Chương 10 tích hợp trực tiếp chứng minh máy tính Lean 4 — công cụ đang thay đổi cách các nhà toán học kiểm chứng định lý hiện đại.",
      "en": "Chapter 10 integrates Lean 4 formal proofs — the proof assistant transforming modern mathematical verification."
    }
  },
  "great-fields": {
    "id": "great-fields",
    "level": 2,
    "parent": "overview",
    "scene": "great-fields",
    "children": [
      "kakeya-dimension"
    ],
    "rel": [
      "pure-proofs"
    ],
    "chapters": [
      "01",
      "02",
      "06"
    ],
    "title": {
      "vi": "Bài toán Mở, Fields Medal & Biên giới Nghiên cứu",
      "en": "Great Problems, Fields Medal & Research Frontiers"
    },
    "lead": {
      "vi": "Những câu hỏi triệu đô (Millennium), bài toán Kakeya, đóng gói hình cầu và đột phá của các chủ nhân Huy chương Fields.",
      "en": "Millennium Prize problems, Kakeya sets, sphere packing, and landmark Fields Medal ideas."
    },
    "what": {
      "vi": "Giải thích bản chất toán học của Giả thuyết Riemann $\\zeta(s)=0$, tập Kakeya 3D, hình học số học và những câu hỏi mở của thế kỷ 21.",
      "en": "Explains the core ideas behind the Riemann Hypothesis $\\zeta(s)=0$, 3D Kakeya sets, arithmetic geometry, and 21st-century open frontiers."
    },
    "how": {
      "vi": "Phân biệt rõ 'ý tưởng cốt lõi' với 'kỹ thuật chứng minh' để bạn đọc hiểu tại sao bài toán lại khó và tạo ra công cụ mới nào.",
      "en": "Separates core intuition from technical machinery so readers grasp why a problem is hard and what theories it birthed."
    },
    "why": {
      "vi": "Các bài toán mở không chỉ là đích đến mà còn là động cơ sinh ra cả những ngành toán mới.",
      "en": "Great open problems are engines that create entire new branches of mathematics."
    },
    "specs": [
      [
        {
          "vi": "Millennium",
          "en": "Millennium"
        },
        {
          "vi": "Riemann $\\zeta(s)$, Navier–Stokes, P vs NP, Yang–Mills",
          "en": "Riemann $\\zeta(s)$, Navier–Stokes, P vs NP, Yang–Mills"
        }
      ],
      [
        {
          "vi": "Fields Medal",
          "en": "Fields Medal"
        },
        {
          "vi": "Đóng gói cầu ($E_8, \\Lambda_{24}$), Kakeya, Langlands",
          "en": "Sphere packing ($E_8, \\Lambda_{24}$), Kakeya, Langlands"
        }
      ]
    ],
    "fact": {
      "vi": "Một tập Kakeya trong $\\mathbb{R}^n$ có thể có độ đo Lebesgue bằng $0$ nhưng vẫn chứa đoạn thẳng đơn vị theo mọi hướng!",
      "en": "A Kakeya set in $\\mathbb{R}^n$ can have Lebesgue measure $0$ yet still contain a unit segment in every direction!"
    }
  },
  "pure-proofs": {
    "id": "pure-proofs",
    "level": 2,
    "parent": "overview",
    "scene": "pure-proofs",
    "children": [
      "elliptic-residues"
    ],
    "rel": [
      "great-fields"
    ],
    "chapters": [
      "04",
      "05",
      "07"
    ],
    "title": {
      "vi": "Vẻ đẹp Thuần khiết & Chứng minh Kinh điển",
      "en": "Pure Beauty & Famous Proofs"
    },
    "lead": {
      "vi": "Những chứng minh 'từ Cuốn Sách' (The Book): thặng dư bậc hai, đường cong elliptic, đếm xác suất và khám phá thực nghiệm.",
      "en": "Proofs 'from The Book': quadratic residues, elliptic curves, probabilistic method, and experimental math."
    },
    "what": {
      "vi": "Gồm chứng minh vô hạn số nguyên tố, luật tương hỗ bậc hai, phân bố điểm trên đường cong elliptic (Buchaev & Tsfasman 2026) và thí nghiệm toán học.",
      "en": "Covers infinitude of primes, quadratic reciprocity, elliptic curve point counts (Buchaev & Tsfasman 2026), and math explorations."
    },
    "how": {
      "vi": "Tái dựng câu chuyện đằng sau mỗi bước ngoặt chứng minh — từ thử nghiệm ví dụ nhỏ đến phát hiện cấu trúc bất biến.",
      "en": "Reconstructs the narrative arc behind each proof turning point — from small experiments to hidden invariants."
    },
    "why": {
      "vi": "Chứng minh đẹp không chỉ xác nhận một mệnh đề đúng mà còn giải thích *vì sao* nó buộc phải đúng.",
      "en": "A great proof does not merely certify truth — it reveals *why* the theorem must be true."
    },
    "specs": [
      [
        {
          "vi": "Số học hiện đại",
          "en": "Modern Number Theory"
        },
        {
          "vi": "Thặng dư bậc hai $\\left(\\frac{a}{p}\\right)$ & $y^2 = x^3 + ax + b$",
          "en": "Quadratic residues $\\left(\\frac{a}{p}\\right)$ & $y^2 = x^3 + ax + b$"
        }
      ],
      [
        {
          "vi": "Phương pháp",
          "en": "Methods"
        },
        {
          "vi": "Phản chứng, bất biến, xác suất Erdős, song ánh",
          "en": "Contradiction, invariants, Erdős probabilistic method, bijections"
        }
      ]
    ],
    "fact": {
      "vi": "Bài 04-16 giới thiệu kết nối bất ngờ giữa thặng dư bậc hai và đường cong elliptic qua video Manim 1080p.",
      "en": "Lesson 04-16 showcases the surprising link between quadratic residues and elliptic curves with a 1080p Manim video."
    }
  },
  "tech-lean4": {
    "id": "tech-lean4",
    "level": 2,
    "parent": "overview",
    "scene": "tech-lean4",
    "children": [
      "lean4-formal"
    ],
    "rel": [
      "pure-proofs"
    ],
    "chapters": [
      "03",
      "09",
      "10"
    ],
    "title": {
      "vi": "Toán học Công nghệ, Giải Turing & Lean 4",
      "en": "Math in Tech, Turing Award & Lean 4"
    },
    "lead": {
      "vi": "Từ mật mã, nén ảnh, học sâu và các cột mốc Giải Turing đến chứng minh kiểm chứng bằng máy với Lean 4.",
      "en": "From cryptography, compression, deep learning, and Turing Award ideas to machine-checked Lean 4 proofs."
    },
    "what": {
      "vi": "Kết nối trực tiếp lý thuyết thuần túy với công nghệ lõi (FFT, SVD, mật mã đường cong elliptic, độ phức tạp tính toán) và trợ lý chứng minh Lean 4.",
      "en": "Bridges pure theory to core technology (FFT, SVD, ECC, computational complexity) and the Lean 4 proof assistant."
    },
    "how": {
      "vi": "Mỗi ứng dụng đều chỉ rõ cơ chế toán học 1-bước cụ thể, còn Chương 10 cho phép kiểm tra từng bước chứng minh bằng trình biên dịch kiểu.",
      "en": "Every application specifies the concrete mathematical mechanism, while Chapter 10 type-checks proofs step by step."
    },
    "why": {
      "vi": "Toán học hiện đại vừa là động cơ của công nghệ số vừa đang bước vào kỷ nguyên đồng hành cùng AI và kiểm chứng hình thức.",
      "en": "Modern math both powers digital technology and is entering an era of AI-assisted formal verification."
    },
    "specs": [
      [
        {
          "vi": "Giải Turing",
          "en": "Turing Award"
        },
        {
          "vi": "Độ phức tạp, mật mã khóa công khai, thuật toán ngẫu nhiên",
          "en": "Complexity, public-key crypto, randomized algorithms"
        }
      ],
      [
        {
          "vi": "Lean 4",
          "en": "Lean 4"
        },
        {
          "vi": "Lý thuyết kiểu phụ thuộc & thư viện Mathlib",
          "en": "Dependent type theory & Mathlib ecosystem"
        }
      ]
    ],
    "fact": {
      "vi": "Theo tương ứng Curry–Howard, một định lý là một kiểu dữ liệu (Type) và một chứng minh là một chương trình có kiểu đó!",
      "en": "Under the Curry–Howard correspondence, a theorem is a Type and its proof is a program of that type!"
    }
  },
  "kakeya-dimension": {
    "id": "kakeya-dimension",
    "level": 3,
    "parent": "great-fields",
    "scene": "kakeya-dimension",
    "children": [],
    "rel": [
      "elliptic-residues"
    ],
    "chapters": [
      "01",
      "02"
    ],
    "title": {
      "vi": "Tập Kakeya: Độ đo Lebesgue vs Số chiều Hausdorff",
      "en": "Kakeya Sets: Lebesgue Measure vs Hausdorff Dimension"
    },
    "lead": {
      "vi": "Vì sao một tập hợp có thể tích bằng $0$ nhưng vẫn có số chiều Hausdorff cực đại bằng $n$?",
      "en": "How can a set have zero volume yet still carry full Hausdorff dimension $n$?"
    },
    "what": {
      "vi": "Phân biệt hai khái niệm 'kích thước' trong giải tích hiện đại: độ đo Lebesgue $\\mu(K)=0$ và số chiều Hausdorff $\\dim_H(K)=n$.",
      "en": "Distinguishes two notions of size in modern analysis: Lebesgue measure $\\mu(K)=0$ vs Hausdorff dimension $\\dim_H(K)=n$."
    },
    "how": {
      "vi": "Dựng các ống kim (Besicovitch) trượt chồng lấp để nén diện tích về $0$ trong khi giữ nguyên mọi hướng quay $360^\\circ$.",
      "en": "Slide overlapping Besicovitch needles to crush volume to $0$ while preserving unit segments in all directions."
    },
    "why": {
      "vi": "Giả thuyết Kakeya là mắt xích trung tâm nối giải tích điều hòa, PDE phân tán và lý thuyết số cộng tính.",
      "en": "The Kakeya conjecture sits at the crossroads of harmonic analysis, dispersive PDEs, and additive combinatorics."
    },
    "specs": [
      [
        {
          "vi": "Độ đo",
          "en": "Measure"
        },
        {
          "vi": "$\\mu_n(K) = 0$ (tồn tại tập Besicovitch)",
          "en": "$\\mu_n(K) = 0$ (Besicovitch sets exist)"
        }
      ],
      [
        {
          "vi": "Số chiều",
          "en": "Dimension"
        },
        {
          "vi": "Giả thuyết: $\\dim_H(K) = n$ trong $\\mathbb{R}^n$",
          "en": "Conjecture: $\\dim_H(K) = n$ in $\\mathbb{R}^n$"
        }
      ]
    ],
    "fact": {
      "vi": "Năm 2025, đột phá về bài toán Kakeya trong $\\mathbb{R}^3$ của Hong Wang & Joshua Zahl đã gây chấn động giới giải tích điều hòa.",
      "en": "The 2025 3D Kakeya breakthrough by Hong Wang & Joshua Zahl electrified modern harmonic analysis."
    }
  },
  "elliptic-residues": {
    "id": "elliptic-residues",
    "level": 3,
    "parent": "pure-proofs",
    "scene": "elliptic-residues",
    "children": [],
    "rel": [
      "lean4-formal"
    ],
    "chapters": [
      "04",
      "05"
    ],
    "title": {
      "vi": "Thặng dư bậc hai & Đường cong Elliptic",
      "en": "Quadratic Residues & Elliptic Curves"
    },
    "lead": {
      "vi": "Từ ký hiệu Legendre $\\left(\\frac{a}{p}\\right)$ đến đếm điểm trên đường cong $E(\\mathbb{F}_p)$ và giới hạn Hasse.",
      "en": "From Legendre symbols $\\left(\\frac{a}{p}\\right)$ to point counting on $E(\\mathbb{F}_p)$ and Hasse's bound."
    },
    "what": {
      "vi": "Khảo sát nghiệm của $y^2 \\equiv x^3+ax+b \\pmod p$ bằng tổng ký hiệu Legendre và cấu trúc nhóm cộng điểm.",
      "en": "Counts solutions to $y^2 \\equiv x^3+ax+b \\pmod p$ via Legendre character sums and the elliptic group law."
    },
    "how": {
      "vi": "Mỗi giá trị $x \\in \\mathbb{F}_p$ cho $1 + \\left(\\frac{x^3+ax+b}{p}\\right)$ điểm, dẫn tới $|\\#E(\\mathbb{F}_p)-(p+1)| \\le 2\\sqrt{p}$.",
      "en": "Each $x\\in\\mathbb{F}_p$ contributes $1+\\left(\\frac{x^3+ax+b}{p}\\right)$ points, obeying $|\\#E(\\mathbb{F}_p)-(p+1)|\\le 2\\sqrt{p}$."
    },
    "why": {
      "vi": "Cấu trúc này vừa là trái tim của chứng minh định lý lớn Fermat vừa bảo vệ giao thức TLS/HTTPS hằng ngày.",
      "en": "This structure powers both Wiles's proof of Fermat's Last Theorem and everyday TLS/HTTPS cryptography."
    },
    "specs": [
      [
        {
          "vi": "Đếm điểm",
          "en": "Point count"
        },
        {
          "vi": "$\\#E(\\mathbb{F}_p) = p+1 + \\sum_{x\\in\\mathbb{F}_p}\\left(\\frac{x^3+ax+b}{p}\\right)$",
          "en": "$\\#E(\\mathbb{F}_p) = p+1 + \\sum_{x\\in\\mathbb{F}_p}\\left(\\frac{x^3+ax+b}{p}\\right)$"
        }
      ],
      [
        {
          "vi": "Chặn Hasse",
          "en": "Hasse bound"
        },
        {
          "vi": "$|\\#E(\\mathbb{F}_p) - (p+1)| \\le 2\\sqrt{p}$",
          "en": "$|\\#E(\\mathbb{F}_p) - (p+1)| \\le 2\\sqrt{p}$"
        }
      ]
    ],
    "fact": {
      "vi": "Tổng ký hiệu Legendre dao động gần như bước đi ngẫu nhiên có biên độ $O(\\sqrt{p})$!",
      "en": "The Legendre symbol sum cancels like a random walk with $O(\\sqrt{p})$ fluctuation!"
    }
  },
  "lean4-formal": {
    "id": "lean4-formal",
    "level": 3,
    "parent": "tech-lean4",
    "scene": "lean4-formal",
    "children": [],
    "rel": [
      "elliptic-residues"
    ],
    "chapters": [
      "09",
      "10"
    ],
    "title": {
      "vi": "Chứng minh Hình thức với Lean 4",
      "en": "Formal Proofs with Lean 4"
    },
    "lead": {
      "vi": "Biến chứng minh toán học trên giấy thành mã kiểm chứng tuyệt đối bởi nhân logic Lean 4.",
      "en": "Translate paper proofs into machine-verified code checked by the Lean 4 kernel."
    },
    "what": {
      "vi": "Giới thiệu Curry–Howard, chiến thuật (tactics: `intro`, `rw`, `simp`, `linarith`) và thư viện Mathlib.",
      "en": "Introduces Curry–Howard, tactics (`intro`, `rw`, `simp`, `linarith`), and the Mathlib library."
    },
    "how": {
      "vi": "Phát biểu định lý thành kiểu phụ thuộc → dùng tactic thu gọn mục tiêu (`goal`) về giả thiết → nhân kernel xác nhận 0 lỗi.",
      "en": "State theorem as a dependent type → reduce goals with tactics → kernel certifies zero gaps."
    },
    "why": {
      "vi": "Loại bỏ hoàn toàn lỗ hổng ẩn trong các chứng minh dài hàng trăm trang và mở đường cho cộng tác người–AI.",
      "en": "Eliminates subtle gaps in hundred-page proofs and enables reliable human–AI mathematical collaboration."
    },
    "specs": [
      [
        {
          "vi": "Tương ứng",
          "en": "Correspondence"
        },
        {
          "vi": "Mệnh đề $\\leftrightarrow$ Type · Chứng minh $\\leftrightarrow$ Term",
          "en": "Proposition $\\leftrightarrow$ Type · Proof $\\leftrightarrow$ Term"
        }
      ],
      [
        {
          "vi": "Kiểm chứng",
          "en": "Verification"
        },
        {
          "vi": "Nhân nhỏ (Small trusted kernel) + Mathlib",
          "en": "Small trusted kernel + Mathlib"
        }
      ]
    ],
    "fact": {
      "vi": "Dự án Liquid Tensor Experiment của Peter Scholze đã được kiểm chứng hoàn chỉnh trong Lean.",
      "en": "Peter Scholze's Liquid Tensor Experiment was completely formalized and verified in Lean."
    }
  }
};

window.EXPLORE_CONFIG = {
  storagePrefix: "math-enthusiast-explore",
  brand: { vi: "Khám phá Math Enthusiast", en: "Math Enthusiast Explorer" }
};
