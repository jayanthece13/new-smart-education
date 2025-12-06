// Panels + overlay
function closeAllPanels(){
  document.getElementById("left-panel").style.left = "-320px";
  document.getElementById("features-panel").classList.remove("active");
  document.getElementById("overlay").style.display = "none";
}

function toggleLeftPanel(){
  const panel = document.getElementById("left-panel");
  const overlay = document.getElementById("overlay");
  if (panel.style.left === "0px") {
    panel.style.left = "-320px";
    overlay.style.display = "none";
  } else {
    panel.style.left = "0px";
    overlay.style.display = "block";
  }
}

function toggleFeatures(){
  const panel = document.getElementById("features-panel");
  const overlay = document.getElementById("overlay");
  panel.classList.toggle("active");
  overlay.style.display = panel.classList.contains("active") ? "block" : "none";
}

// Modals
function openModal(type){
  document.getElementById(type+"-modal").style.display = "flex";
  closeAllPanels();
}
function closeModal(type){
  document.getElementById(type+"-modal").style.display = "none";
}
function switchModal(from,to){
  closeModal(from);
  openModal(to);
}
window.addEventListener("click", (e)=>{
  if (e.target.classList && e.target.classList.contains("modal")) {
    e.target.style.display = "none";
  }
});

// Demo logic (quiz/progress/lesson/community)
function checkAnswer(correct){
  const result = document.getElementById("quiz-result");
  if (!result) return;
  result.textContent = correct ? "✅ Correct!" : "❌ Wrong, try again!";
  result.style.color = correct ? "green" : "red";
}

let progressValue = 0;
function increaseProgress(){
  const bar = document.getElementById("progress");
  if (!bar) return;
  if (progressValue < 100){
    progressValue += 20;
    bar.style.width = progressValue + "%";
    bar.textContent  = progressValue + "%";
  }
}

let points = 0, streak = 0;
function earnPoints(){
  const p = document.getElementById("points");
  const s = document.getElementById("streak");
  if (!p || !s) return;
  points += 10; streak += 1;
  p.textContent = points; s.textContent = streak;
}

function sendMessage(){
  const user = document.getElementById("username");
  const text = document.getElementById("msg");
  const container = document.getElementById("messages");
  if (user && text && container && user.value && text.value){
    const div = document.createElement("div");
    div.textContent = user.value + ": " + text.value;
    container.appendChild(div);
    text.value = "";
  }
}


let strip = document.querySelector(".strip");
let cards = document.querySelectorAll(".strip .card");
let index = 0;

setInterval(() => {
  index = (index + 1) % cards.length;
  strip.style.transform = `translateX(-${index * 100}%)`;
}, 5000); // every 5 seconds
