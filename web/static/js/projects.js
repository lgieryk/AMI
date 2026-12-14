/* SPDX-FileCopyrightText: 2026 Łukasz Gieryk
 * SPDX-License-Identifier: MIT */

(() => {
const grid = document.querySelector('.project-grid');
if (!grid || !document.querySelector('#project-details')) return;
const ui = JSON.parse(document.querySelector('#project-ui').textContent);
const label = (text, values) => text.replace(/\{(\w+)\}/g, (_, key) => values[key]);
const cards = [...grid.querySelectorAll('.project-card')];
const panel = document.querySelector('#project-details');
const panelHome = document.createComment('Project details storage');
const closeButton = panel.querySelector('.close-details');
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
const downloadButton = panel.querySelector('.download-button');
panel.before(panelHome);
let selectedProject = null;
let selectedButton = null;
let originalPosition = null;
let originalContent = null;
let animations = [];
let transitionId = 0;
let activeLevel = null;
let activeTag = null;
const levelButtons = [...document.querySelectorAll('[data-level-filter]')];
const resetFilter = document.querySelector('.filter-reset');
const projectTags = project => project.dataset.tags.split('|').map(tag => tag.trim()).filter(Boolean);
const tagNames = [...new Set(cards.flatMap(projectTags))].sort((a, b) => a.localeCompare(b, document.documentElement.lang));
const tagButtons = tagNames.map(tag => {
  const button = document.createElement('button');
  button.type = 'button';
  button.dataset.tagFilter = tag;
  button.textContent = tag;
  button.setAttribute('aria-pressed', 'false');
  button.setAttribute('aria-controls', 'project-grid');
  return button;
});
document.querySelector('.tag-filters').append(...tagButtons);

function visibleCards() {
  return cards.filter(card => !card.hidden);
}

function matchesFilters(card) {
  return (!activeLevel || card.dataset.level === activeLevel)
    && (!activeTag || projectTags(card).includes(activeTag));
}

function positions() {
  return new Map(visibleCards().map(project => {
    const bounds = project.getBoundingClientRect();
    return [project, {
      left: bounds.left, top: bounds.top, width: bounds.width, height: bounds.height,
      imageHeight: project.querySelector('.project-image').getBoundingClientRect().height,
    }];
  }));
}

function columnCount() {
  return getComputedStyle(grid).gridTemplateColumns.split(' ').length;
}

function animateLayout(before, changedProject) {
  animations.forEach(animation => animation.cancel());
  animations = [];
  if (reducedMotion.matches) return Promise.resolve();

  if (columnCount() === 1) {
    const from = before.get(changedProject);
    const to = changedProject.getBoundingClientRect();
    const image = changedProject.querySelector('.project-image');
    const imageHeight = image.getBoundingClientRect().height;
    const timing = { duration: 420, easing: 'cubic-bezier(.22, 1, .36, 1)' };
    animations.push(changedProject.animate([
      { height: `${from.height}px` }, { height: `${to.height}px` },
    ], timing));
    animations.push(image.animate([
      { height: `${from.imageHeight}px` }, { height: `${imageHeight}px` },
    ], timing));
    const content = selectedProject ? panel : changedProject.querySelector('.project-content');
    animations.push(content.animate([
      { opacity: 0 }, { opacity: 1 },
    ], { duration: 260, delay: 80, fill: 'backwards' }));
    return Promise.all(animations.map(animation => animation.finished.catch(() => {})));
  }

  visibleCards().forEach(project => {
    const from = before.get(project);
    const to = project.getBoundingClientRect();
    if (!from || !to.width || !to.height) return;
    const x = from.left - to.left;
    const y = from.top - to.top;
    const scaleX = from.width / to.width;
    const scaleY = from.height / to.height;
    if (Math.abs(x) < 1 && Math.abs(y) < 1 && Math.abs(scaleX - 1) < .01 && Math.abs(scaleY - 1) < .01) return;
    animations.push(project.animate([
      { transformOrigin: 'top left', transform: `translate(${x}px, ${y}px) scale(${scaleX}, ${scaleY})` },
      { transformOrigin: 'top left', transform: 'none' },
    ], { duration: 420, easing: 'cubic-bezier(.22, 1, .36, 1)' }));
  });
  return Promise.all(animations.map(animation => animation.finished.catch(() => {})));
}

function placeProject() {
  const columns = columnCount();
  originalPosition.hidden = columns === 1;
  if (columns === 1) {
    originalPosition.after(selectedProject);
    return;
  }
  const visible = visibleCards();
  const index = visible.indexOf(selectedProject);
  const rowEnd = visible[Math.min(Math.floor(index / columns) * columns + columns - 1, visible.length - 1)];
  (rowEnd === selectedProject ? originalPosition : rowEnd).after(selectedProject);
}

function scrollToProject(project) {
  project.scrollIntoView({
    block: project.getBoundingClientRect().height > innerHeight - 48 ? 'start' : 'nearest',
    behavior: reducedMotion.matches ? 'instant' : 'smooth',
  });
}

function restoreProject() {
  panel.hidden = true;
  panelHome.after(panel);
  selectedProject.classList.remove('is-expanded');
  originalContent.inert = false;
  selectedProject.append(originalContent);
  originalPosition.replaceWith(selectedProject);
  selectedButton.setAttribute('aria-expanded', 'false');
  selectedButton.setAttribute('aria-label', selectedButton.dataset.closedLabelAccessible);
  selectedProject = null;
  selectedButton = null;
  originalPosition = null;
  originalContent = null;
}

function closeProject() {
  const transition = ++transitionId;
  const before = positions();
  const project = selectedProject;
  const button = selectedButton;
  restoreProject();
  button.focus({ preventScroll: true });
  animateLayout(before, project).then(() => {
    if (transition === transitionId && !selectedProject) scrollToProject(project);
  });
}

document.querySelectorAll('[data-open-project]').forEach(button => {
  const project = button.closest('article');
  const title = project.querySelector('h3').textContent.replace(/\s+/g, ' ').trim();
  const description = project.querySelector('p').textContent;
  button.setAttribute('aria-label', label(ui.open_label, { title }));
  button.dataset.closedLabelAccessible = button.getAttribute('aria-label');

  button.addEventListener('click', () => {
    const transition = ++transitionId;
    const before = positions();
    if (selectedProject) restoreProject();

    selectedProject = project;
    selectedButton = button;
    originalPosition = document.createElement('div');
    originalPosition.className = 'project-slot';
    const imageSpace = document.createElement('div');
    imageSpace.className = 'slot-image';
    imageSpace.setAttribute('aria-hidden', 'true');
    const slotClose = closeButton.cloneNode(true);
    slotClose.className = 'button-primary slot-close';
    slotClose.setAttribute('aria-label', label(ui.close_label, { title }));
    slotClose.setAttribute('aria-controls', 'project-details');
    slotClose.setAttribute('aria-expanded', 'true');
    slotClose.addEventListener('click', closeProject);
    originalContent = project.querySelector('.project-content');
    originalContent.inert = true;
    originalPosition.append(imageSpace, originalContent, slotClose);
    project.before(originalPosition);
    panel.querySelector('#detail-title').textContent = title;
    panel.querySelector('#detail-description').textContent = description;
    for (const field of ['requirements', 'prerequisites']) {
      const value = project.dataset[field] || '';
      panel.querySelector(`#detail-${field}`).textContent = value;
      panel.querySelector(`#detail-${field}-group`).hidden = !value;
    }
    const level = project.dataset.levelLabel;
    panel.querySelector('#detail-level').hidden = !level;
    panel.querySelector('#detail-level-name').textContent = level;
    panel.querySelector('#detail-level-icon').textContent = project.dataset.levelIcon;
    panel.querySelector('#detail-level').setAttribute('aria-label', label(ui.level_label, { level }));
    const age = project.dataset.age;
    panel.querySelector('#detail-age').textContent = age ? `${age}+` : '';
    panel.querySelector('.suggested-age').hidden = !age;
    downloadButton.href = project.dataset.download;
    panel.querySelector('#detail-tags').replaceChildren(...projectTags(project).map(tag => {
      const item = document.createElement('li');
      item.textContent = tag;
      return item;
    }));

    project.append(panel);
    project.classList.add('is-expanded');
    placeProject();
    button.setAttribute('aria-expanded', 'true');
    button.setAttribute('aria-label', label(ui.close_label, { title }));
    panel.hidden = false;
    panel.focus({ preventScroll: true });
    animateLayout(before, project).then(() => {
      if (transition === transitionId && selectedProject === project) scrollToProject(project);
    });
  });
});

closeButton.addEventListener('click', closeProject);
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && selectedProject) closeProject();
});
window.addEventListener('resize', () => {
  if (selectedProject) {
    transitionId++;
    animations.forEach(animation => animation.cancel());
    animations = [];
    placeProject();
  }
});

function filterProjects() {
  transitionId++;
  animations.forEach(animation => animation.cancel());
  animations = [];
  if (selectedProject) restoreProject();
  cards.forEach(card => {
    card.hidden = !matchesFilters(card);
  });
  levelButtons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.levelFilter === activeLevel)));
  tagButtons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.tagFilter === activeTag)));
  resetFilter.hidden = !activeLevel && !activeTag;
  const count = visibleCards().length;
  const levelLabel = levelButtons.find(button => button.dataset.levelFilter === activeLevel)?.textContent.trim();
  const criteria = [levelLabel, activeTag].filter(Boolean).join(', ');
  document.querySelector('#filter-status').textContent = criteria
    ? label(ui.filtered_status, { count, filters: criteria })
    : label(ui.all_status, { count: cards.length });
}

levelButtons.forEach(button => {
  button.addEventListener('click', () => {
    const level = button.dataset.levelFilter;
    activeLevel = activeLevel === level ? null : level;
    if (!cards.some(matchesFilters)) activeTag = null;
    filterProjects();
  });
});
tagButtons.forEach(button => {
  button.addEventListener('click', () => {
    const tag = button.dataset.tagFilter;
    activeTag = activeTag === tag ? null : tag;
    if (!cards.some(matchesFilters)) activeLevel = null;
    filterProjects();
  });
});
resetFilter.addEventListener('click', () => {
  const previousButton = levelButtons.find(button => button.dataset.levelFilter === activeLevel)
    || tagButtons.find(button => button.dataset.tagFilter === activeTag);
  activeLevel = null;
  activeTag = null;
  filterProjects();
  previousButton?.focus({ preventScroll: true });
});
filterProjects();

})();
