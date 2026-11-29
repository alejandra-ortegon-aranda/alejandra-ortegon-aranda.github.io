/* ---- Datos editables ---- */
const AUTHOR = "Alejandra Ortegon Aranda";
const VIDEO_URL = ""; // Pega aquí el enlace de YouTube o Drive del video de la actividad 18

const an = document.getElementById("authorName"); if (an) an.textContent = AUTHOR;
document.querySelectorAll(".authorInline").forEach(el => el.textContent = AUTHOR);

const vlink = document.getElementById("videoLink");
if (!vlink) {}
else if (VIDEO_URL) {
  vlink.href = VIDEO_URL; vlink.target = "_blank"; vlink.rel = "noopener";
} else {
  document.getElementById("videoCap").textContent = "Enlace del video pendiente";
}

/* ---- Constructor Creative Commons ---- */
const ccInfo = {
  "by":       ["Atribución 4.0 Internacional", "Permite cualquier uso, incluso comercial y con modificaciones, siempre que se cite al autor."],
  "by-sa":    ["Atribución-CompartirIgual 4.0 Internacional", "Permite cualquier uso y modificación, también comercial, si se cita al autor y las obras derivadas usan la misma licencia."],
  "by-nd":    ["Atribución-SinDerivadas 4.0 Internacional", "Permite compartir copias exactas, incluso con fines comerciales, citando al autor. No permite modificarla."],
  "by-nc":    ["Atribución-NoComercial 4.0 Internacional", "Permite usar y modificar la obra citando al autor, pero no con fines comerciales."],
  "by-nc-sa": ["Atribución-NoComercial-CompartirIgual 4.0 Internacional", "Permite modificar sin fines comerciales, citando al autor y compartiendo las derivadas con la misma licencia."],
  "by-nc-nd": ["Atribución-NoComercial-SinDerivadas 4.0 Internacional", "La más restrictiva: solo permite compartir copias exactas, sin fines comerciales y citando al autor."]
};
const chipNames = { by: "BY · Atribución", nc: "NC · No comercial", sa: "SA · Compartir igual", nd: "ND · Sin derivadas" };
function updateCC() {
  const f = document.getElementById("ccForm");
  const com = f.querySelector("input[name=com]:checked").value;
  const mod = f.querySelector("input[name=mod]:checked").value;
  const parts = ["by"];
  if (com === "no") parts.push("nc");
  if (mod === "sa") parts.push("sa");
  if (mod === "no") parts.push("nd");
  const key = parts.join("-");
  document.getElementById("ccCode").textContent = "CC " + key.toUpperCase() + " 4.0";
  document.getElementById("ccName").textContent = ccInfo[key][0];
  document.getElementById("ccDesc").textContent = ccInfo[key][1];
  document.getElementById("ccChips").innerHTML = parts.map(p => '<span class="chip">' + chipNames[p] + '</span>').join("");
  document.getElementById("ccLink").href = "https://creativecommons.org/licenses/" + key + "/4.0/deed.es";
}
if (document.getElementById("ccForm")) { document.getElementById("ccForm").addEventListener("change", updateCC); updateCC(); }

/* ---- Autoevaluación de privacidad ---- */
const boxes = document.querySelectorAll("#habits input");
function updateScore() {
  const n = [...boxes].filter(b => b.checked).length;
  document.getElementById("scoreN").textContent = n;
  document.getElementById("scoreBar").style.width = (n / boxes.length * 100) + "%";
  let msg = "Marca los hábitos que ya practicas para ver tu resultado.";
  if (n > 0 && n <= 3) msg = "Tu privacidad está expuesta. Empieza por la verificación en dos pasos y por contraseñas distintas.";
  else if (n >= 4 && n <= 6) msg = "Vas bien, pero hay huecos. Revisa los hábitos que no marcaste.";
  else if (n >= 7) msg = "Tienes buenos hábitos. Compártelos con tu familia y tus compañeros.";
  document.getElementById("scoreMsg").textContent = msg;
}
if (boxes.length) { boxes.forEach(b => b.addEventListener("change", updateScore)); updateScore(); }

/* ---- Semana de hábitos ---- */
const HABITS = ["Aprender todos los días", "Planificar y cumplir", "Usar la tecnología a propósito", "Construir mi marca personal", "Inteligencia financiera"];
const trackBody = document.querySelector("#tracker tbody");
if (trackBody) {
  const KEY = "bitacora-habitos-semana";
  let saved = [];
  try { saved = JSON.parse(localStorage.getItem(KEY) || "[]"); } catch (e) { saved = []; }
  trackBody.innerHTML = HABITS.map((h, i) => "<tr><td>" + h + "</td>" +
    [0,1,2,3,4,5,6].map(d => '<td><input type="checkbox" id="t' + i + '-' + d + '" aria-label="' + h + ', día ' + (d + 1) + '"' + (saved.includes(i + "-" + d) ? " checked" : "") + "></td>").join("") + "</tr>").join("");
  const all = trackBody.querySelectorAll("input");
  function updateTrack() {
    const on = [...all].filter(b => b.checked).map(b => b.id.slice(1));
    try { localStorage.setItem(KEY, JSON.stringify(on)); } catch (e) {}
    const n = on.length;
    document.getElementById("trackN").textContent = n;
    document.getElementById("trackBar").style.width = (n / 35 * 100) + "%";
    let msg = "Empieza por un hábito y un día.";
    if (n > 0 && n < 15) msg = "Buen comienzo. La constancia vale más que la intensidad.";
    else if (n >= 15 && n < 28) msg = "Vas por buen camino: tus hábitos ya se están acumulando.";
    else if (n >= 28) msg = "Semana excelente. Así se construye el éxito.";
    document.getElementById("trackMsg").textContent = msg;
  }
  all.forEach(b => b.addEventListener("change", updateTrack));
  document.getElementById("trackReset").addEventListener("click", () => { all.forEach(b => b.checked = false); updateTrack(); });
  updateTrack();
}
