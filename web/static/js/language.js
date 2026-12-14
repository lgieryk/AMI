/* SPDX-FileCopyrightText: 2026 Łukasz Gieryk
 * SPDX-License-Identifier: MIT */

(() => {
  const storageKey = 'ami-language';
  document.querySelectorAll('a[data-language]').forEach(link => {
    link.addEventListener('click', () => {
      try { localStorage.setItem(storageKey, link.dataset.language); } catch {}
    });
  });
  if (!document.documentElement.hasAttribute('data-language-redirect')) return;
  const supported = JSON.parse(document.documentElement.dataset.languages);
  let saved;
  try { saved = localStorage.getItem(storageKey); } catch {}
  const preferences = [saved, ...(navigator.languages || [navigator.language])].filter(Boolean);
  let chosen;
  for (const preference of preferences) {
    const exact = supported.find(code => code.toLowerCase() === preference.toLowerCase());
    const base = supported.find(code => code.toLowerCase() === preference.toLowerCase().split('-')[0]);
    if (exact || base) { chosen = exact || base; break; }
  }
  chosen ||= supported.includes('en') ? 'en' : supported[0];
  location.replace(new URL(`${chosen}/index.html${location.hash}`, location.href));
})();
