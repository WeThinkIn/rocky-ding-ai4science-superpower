/* The pages and links remain readable with scripting disabled.
   Both small examples have exact counterparts in the linked Lean sources. */
"use strict";

const chinese = document.documentElement.lang.startsWith("zh");
const choose = (en, zh) => chinese ? zh : en;

function cubicRoot() {
  // On [1, 2] the cubic decreases strictly and its endpoint signs differ.
  let a = 1, b = 2;
  for (let k = 0; k < 48; k++) {
    const x = (a + b) / 2;
    if (x * x * (x - 8) + 8 > 0) a = x;
    else b = x;
  }
  return (a + b) / 2;
}

function setupCycle(panel) {
  const vertices = [...panel.querySelectorAll("[data-vertex]")];
  const presets = [...panel.querySelectorAll("[data-signs]")];
  const signs = Array.from("++++-");

  function render() {
    const changes = signs.filter((sign, i) => sign !== signs[(i + 1) % 5]).length;
    // The four characteristic-polynomial classes in cycle.py yield three
    // distinct third eigenvalues. Both classes with two sign changes give 2.
    const lambda = changes === 0 ? 1 + Math.sqrt(5) : changes === 2 ? 2 : cubicRoot();
    panel.querySelector("[data-value]").textContent =
      lambda === 2 ? "2" : "≈ " + lambda.toFixed(6);
    panel.querySelector("[data-pattern]").textContent = signs.join(" ").replaceAll("-", "−");
    panel.querySelector("[data-changes]").textContent =
      choose(changes + " sign changes", "环上变号 " + changes + " 次");
    vertices.forEach((node, i) => {
      const plus = signs[i] === "+";
      node.textContent = plus ? "+" : "−";
      node.setAttribute("aria-pressed", String(plus));
      node.setAttribute("aria-label", choose(
        "Vertex " + (i + 1) + (plus ? ", positive" : ", negative") + ". Flip sign",
        "顶点 " + (i + 1) + (plus ? " 为正" : " 为负") + "，切换符号"));
    });
    for (const button of presets) {
      button.setAttribute("aria-pressed", String(button.dataset.signs === signs.join("")));
    }
  }

  vertices.forEach((node, i) => node.addEventListener("click", () => {
    signs[i] = signs[i] === "+" ? "-" : "+";
    render();
  }));
  for (const button of presets) {
    button.addEventListener("click", () => {
      signs.splice(0, signs.length, ...button.dataset.signs);
      render();
    });
  }
  render();
  panel.hidden = false;
}

function integerPairs(form, m) {
  // Each form is at least x² + y². In particular the middle form equals
  // (x+y)² + 2x² + 6y². This finite square therefore contains every solution.
  const radius = Math.floor(Math.sqrt(m));
  const points = [];
  for (let x = -radius; x <= radius; x++) {
    for (let y = -radius; y <= radius; y++) {
      if (form(x, y) === m) points.push("(" + x + ", " + y + ")");
    }
  }
  return points;
}

function setupLattice(panel) {
  const forms = [
    (x, y) => x*x + 20*y*y,
    (x, y) => 3*x*x + 2*x*y + 7*y*y,
    (x, y) => 4*x*x + 5*y*y
  ];
  const rows = panel.querySelectorAll("tbody tr");
  const controls = panel.querySelectorAll("[data-degree]");

  function render(m) {
    forms.forEach((form, i) => {
      const points = integerPairs(form, m);
      rows[i].cells[1].textContent = String(points.length);
      rows[i].cells[2].textContent = points.join("  ") || "∅";
    });
    for (const button of controls) {
      button.setAttribute("aria-pressed", String(Number(button.dataset.degree) === m));
    }
  }
  for (const button of controls) {
    button.addEventListener("click", () => render(Number(button.dataset.degree)));
  }
  render(3);
  panel.hidden = false;
}

document.querySelectorAll('[data-example="cycle"]').forEach(setupCycle);
document.querySelectorAll('[data-example="lattice"]').forEach(setupLattice);

// Preserve the reader's chosen section when switching languages.
const language = document.querySelector(".lang");
function syncAnchor() {
  language.hash = location.hash;
}
window.addEventListener("hashchange", syncAnchor);
syncAnchor();
