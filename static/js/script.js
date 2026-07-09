// ProjectForge AI — small UI behaviors

document.addEventListener("DOMContentLoaded", () => {

  // Show a loading state on the generator form so it's clear the AI call
  // (which can take a few seconds) is in progress, not frozen.
  const form = document.getElementById("generatorForm");
  if (form) {
    form.addEventListener("submit", () => {
      const btn = document.getElementById("generateSubmitBtn");
      if (btn) {
        btn.disabled = true;
        btn.innerHTML = `<span class="spinner-inline"></span> Generating...`;
      }
    });
  }

  // "Copy README" button on the result page.
  document.querySelectorAll(".copy-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const targetId = btn.dataset.copyTarget;
      const target = document.getElementById(targetId);
      if (!target) return;

      navigator.clipboard.writeText(target.innerText).then(() => {
        const original = btn.textContent;
        btn.textContent = "Copied!";
        setTimeout(() => (btn.textContent = original), 1500);
      });
    });
  });

});
