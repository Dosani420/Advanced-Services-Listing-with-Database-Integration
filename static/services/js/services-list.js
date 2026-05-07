const state = {
  page: 1,
  pageSize: 6,
  category: '',
  search: '',
};

const CACHE_TTL_MS = 60 * 1000;

const loadingState = document.getElementById('loadingState');
const errorState = document.getElementById('errorState');
const emptyState = document.getElementById('emptyState');
const servicesGrid = document.getElementById('servicesGrid');
const pagination = document.getElementById('pagination');
const categoryButtons = document.getElementById('categoryButtons');
const searchInput = document.getElementById('searchInput');
const retryBtn = document.getElementById('retryBtn');

function setStateView(mode) {
  loadingState.classList.toggle('hidden', mode !== 'loading');
  errorState.classList.toggle('hidden', mode !== 'error');
  emptyState.classList.toggle('hidden', mode !== 'empty');
  if (mode !== 'loaded') {
    servicesGrid.classList.toggle('hidden', true);
    pagination.classList.toggle('hidden', true);
    return;
  }
  servicesGrid.classList.toggle('hidden', false);
  pagination.classList.toggle('hidden', false);
}

function cacheKey(url) {
  return `services-cache:${url}`;
}

async function fetchWithCache(url) {
  const key = cacheKey(url);
  const cached = localStorage.getItem(key);

  if (cached) {
    try {
      const parsed = JSON.parse(cached);
      if (Date.now() - parsed.timestamp < CACHE_TTL_MS) {
        return parsed.value;
      }
    } catch (err) {
      localStorage.removeItem(key);
    }
  }

  const response = await fetch(url, {
    headers: { Accept: 'application/json' },
  });

  if (!response.ok) {
    throw new Error(`Request failed with status ${response.status}`);
  }

  const value = await response.json();
  localStorage.setItem(key, JSON.stringify({ value, timestamp: Date.now() }));
  return value;
}

function serviceCard(service, index) {
  const price = service.price ? `$${service.price}` : 'Custom pricing';
  const media = service.image_url
    ? `<img class="card-media" src="${service.image_url}" alt="${service.title}">`
    : '<div class="card-media"></div>';

  return `
    <article class="card" style="animation-delay:${index * 40}ms">
      ${media}
      <div class="card-top">
        <span class="pill">${service.category}</span>
        <span>${service.icon || 'Service'}</span>
      </div>
      <h3>${service.title}</h3>
      <p>${service.description}</p>
      <div class="card-top">
        <span class="price">${price}</span>
        <a class="btn" href="/services/${service.slug}/">View Details</a>
      </div>
    </article>
  `;
}

function renderCategories(categories) {
  const allCategories = ['All', ...categories];
  categoryButtons.innerHTML = allCategories
    .map((categoryLabel) => {
      const normalized = categoryLabel === 'All' ? '' : categoryLabel;
      const isActive = state.category.toLowerCase() === normalized.toLowerCase();
      return `<button class="btn ${isActive ? 'active' : ''}" data-category="${normalized}">${categoryLabel}</button>`;
    })
    .join('');
}

function renderPagination(meta) {
  if (meta.total_pages <= 1) {
    pagination.innerHTML = '';
    return;
  }

  const buttons = [];
  buttons.push(`<button class="btn page-button" data-page="${meta.page - 1}" ${meta.has_previous ? '' : 'disabled'}>Prev</button>`);
  for (let page = 1; page <= meta.total_pages; page += 1) {
    buttons.push(`<button class="btn page-button ${page === meta.page ? 'active' : ''}" data-page="${page}">${page}</button>`);
  }
  buttons.push(`<button class="btn page-button" data-page="${meta.page + 1}" ${meta.has_next ? '' : 'disabled'}>Next</button>`);
  pagination.innerHTML = buttons.join('');
}

function buildQueryString() {
  const params = new URLSearchParams({
    page: String(state.page),
    page_size: String(state.pageSize),
  });

  if (state.category) {
    params.set('category', state.category);
  }

  if (state.search) {
    params.set('search', state.search);
  }

  return params.toString();
}

async function loadServices() {
  setStateView('loading');

  try {
    const response = await fetchWithCache(`/api/services/?${buildQueryString()}`);
    if (!response.success) {
      throw new Error(response.error || 'Unexpected API response.');
    }

    renderCategories(response.meta.available_categories || []);

    if (!response.data.length) {
      setStateView('empty');
      return;
    }

    servicesGrid.innerHTML = response.data.map(serviceCard).join('');
    renderPagination(response.meta);
    setStateView('loaded');
  } catch (err) {
    setStateView('error');
  }
}

let searchDebounceId;
searchInput.addEventListener('input', (event) => {
  clearTimeout(searchDebounceId);
  searchDebounceId = setTimeout(() => {
    state.search = event.target.value.trim();
    state.page = 1;
    loadServices();
  }, 260);
});

categoryButtons.addEventListener('click', (event) => {
  const button = event.target.closest('button[data-category]');
  if (!button) {
    return;
  }
  state.category = button.dataset.category;
  state.page = 1;
  loadServices();
});

pagination.addEventListener('click', (event) => {
  const button = event.target.closest('button[data-page]');
  if (!button || button.disabled) {
    return;
  }
  state.page = Number(button.dataset.page);
  loadServices();
});

retryBtn.addEventListener('click', () => {
  loadServices();
});

loadServices();
