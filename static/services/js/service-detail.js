const detailLayout = document.querySelector('.detail-layout');
const detailCard = document.getElementById('detailCard');
const detailLoading = document.getElementById('detailLoading');
const detailError = document.getElementById('detailError');
const detailRetryBtn = document.getElementById('detailRetryBtn');

const slug = detailLayout.dataset.slug;

function setDetailState(mode) {
  detailLoading.classList.toggle('hidden', mode !== 'loading');
  detailError.classList.toggle('hidden', mode !== 'error');
  detailCard.classList.toggle('hidden', mode !== 'loaded');
}

function renderDetail(service) {
  const price = service.price ? `$${service.price}` : 'Custom pricing';
  const image = service.image_url
    ? `<img class="detail-hero" src="${service.image_url}" alt="${service.title}">`
    : '<div class="detail-hero"></div>';

  detailCard.innerHTML = `
    ${image}
    <div class="detail-content">
      <span class="pill">${service.category}</span>
      <h1>${service.title}</h1>
      <p>${service.description}</p>
      <p>${service.details || ''}</p>
      <p class="price">Price: ${price}</p>
      <a class="btn cta" href="/services/#contact">Order Now</a>
    </div>
  `;
}

async function loadServiceDetails() {
  setDetailState('loading');
  try {
    const response = await fetch(`/api/services/${slug}/`, {
      headers: { Accept: 'application/json' },
    });

    if (!response.ok) {
      throw new Error(`Request failed with status ${response.status}`);
    }

    const payload = await response.json();
    if (!payload.success || !payload.data) {
      throw new Error(payload.error || 'Invalid payload.');
    }

    renderDetail(payload.data);
    setDetailState('loaded');
  } catch (err) {
    setDetailState('error');
  }
}

detailRetryBtn.addEventListener('click', loadServiceDetails);
loadServiceDetails();
