const motionPreference = window.matchMedia("(prefers-reduced-motion: reduce)");
const greeting = document.querySelector("[data-typing]");
const hero = greeting?.closest(".hero");

if (greeting && hero && !motionPreference.matches) {
  const letterInterval = 88;
  const caretHold = 250;
  hero.classList.add("is-typing");
  const original = [...greeting.childNodes].map((node) => node.cloneNode(true));
  const walker = document.createTreeWalker(greeting, NodeFilter.SHOW_TEXT);
  const textNodes = [];
  while (walker.nextNode()) textNodes.push(walker.currentNode);

  const letters = [];
  for (const node of textNodes) {
    const fragment = document.createDocumentFragment();
    for (const character of node.textContent) {
      if (/\s/.test(character)) {
        fragment.append(character);
        continue;
      }
      const letter = document.createElement("span");
      letter.className = "typed-letter";
      letter.textContent = character;
      letters.push(letter);
      fragment.append(letter);
    }
    node.replaceWith(fragment);
  }

  let frame = 0;
  let shown = 0;
  let startTime;
  const finish = () => {
    cancelAnimationFrame(frame);
    greeting.replaceChildren(...original);
    hero.classList.remove("is-typing");
    if (!motionPreference.matches) hero.classList.add("intro-complete");
    motionPreference.removeEventListener("change", onMotionChange);
  };
  const onMotionChange = (event) => {
    if (event.matches) finish();
  };
  function revealLetters(time) {
    startTime ??= time;
    const next = Math.min(letters.length, 1 + Math.floor((time - startTime) / letterInterval));
    if (next !== shown) {
      letters[shown - 1]?.classList.remove("is-caret");
      for (let index = shown; index < next; index += 1) {
        letters[index].classList.add("is-visible");
      }
      letters[next - 1]?.classList.add("is-caret");
      shown = next;
    }
    if (time - startTime < (letters.length - 1) * letterInterval + caretHold) {
      frame = requestAnimationFrame(revealLetters);
    } else {
      finish();
    }
  }
  motionPreference.addEventListener("change", onMotionChange);
  frame = requestAnimationFrame(revealLetters);
}

const skills = document.querySelector(".skills-band");
const toggle = skills?.querySelector(".ticker-toggle");

if (toggle) {
  skills.classList.add("is-live");
  toggle.hidden = false;
  toggle.addEventListener("click", () => {
    const paused = skills.classList.toggle("is-paused");
    toggle.setAttribute("aria-pressed", String(paused));
  });
}
