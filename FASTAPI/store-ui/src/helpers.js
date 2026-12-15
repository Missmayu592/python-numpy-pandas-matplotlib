const ICONS = [
  [/phone|mobile/i, "📱"], [/pad|tablet/i, "📲"], [/head|ear|audio|speaker/i, "🎧"],
  [/laptop|notebook|macbook/i, "💻"], [/watch/i, "⌚"], [/camera/i, "📷"], [/tv|monitor|screen/i, "🖥️"],
  [/keyboard/i, "⌨️"], [/mouse/i, "🖱️"], [/game|console|controller/i, "🎮"], [/drone/i, "🚁"],
  [/book/i, "📚"], [/shoe|sneaker/i, "👟"], [/bag/i, "🎒"], [/coffee/i, "☕"],
];
export const iconFor = (name = "") => (ICONS.find(([re]) => re.test(name)) || [0, "📦"])[1];

const TILES = [
  ["#5b4bff", "#a89cff"], ["#ff6b57", "#ffb199"], ["#10b981", "#8be3c1"],
  ["#0ea5e9", "#9bdcff"], ["#f59e0b", "#ffd98a"], ["#ec4899", "#ffb3d6"],
];
export const tileFor = (id = 0) => TILES[Math.abs(id) % TILES.length];

export const money = (n) =>
  new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" }).format(Number(n) || 0);

export const stockState = (q) =>
  q <= 0 ? { label: "Out of stock", tone: "out" } : q <= 5 ? { label: "Low stock", tone: "low" } : { label: "In stock", tone: "ok" };
