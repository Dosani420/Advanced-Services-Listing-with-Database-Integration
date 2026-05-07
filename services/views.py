from django.core.paginator import EmptyPage, Paginator
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render

from .models import Service


def _method_not_allowed():
	return JsonResponse(
		{'success': False, 'error': 'Method not allowed.'},
		status=405,
	)


def _bad_request(message):
	return JsonResponse(
		{'success': False, 'error': message},
		status=400,
	)


def _serialize_service(service, include_details=False):
	payload = {
		'id': service.id,
		'title': service.title,
		'slug': service.slug,
		'description': service.description,
		'icon': service.icon,
		'image_url': service.image_url,
		'category': service.category,
		'status': service.status,
		'created_at': service.created_at.isoformat(),
		'price': str(service.price) if service.price is not None else None,
	}
	if include_details:
		payload['details'] = service.details
	return payload


def services_page(request):
	return render(request, 'services/list.html')


def service_detail_page(request, slug):
	return render(request, 'services/detail.html', {'slug': slug})


def api_services(request):
	if request.method != 'GET':
		return _method_not_allowed()

	queryset = Service.objects.filter(status=Service.Status.ACTIVE)
	category_filter = request.GET.get('category', '').strip()
	search = request.GET.get('search', '').strip()

	if category_filter:
		queryset = queryset.filter(category__iexact=category_filter)

	if search:
		queryset = queryset.filter(
			Q(title__icontains=search)
			| Q(description__icontains=search)
			| Q(details__icontains=search)
			| Q(category__icontains=search)
		)

	page_size_raw = request.GET.get('page_size', '6')
	page_raw = request.GET.get('page', '1')

	try:
		page = int(page_raw)
		page_size = int(page_size_raw)
	except ValueError:
		return _bad_request('page and page_size must be valid integers.')

	if page < 1:
		return _bad_request('page must be greater than or equal to 1.')

	if page_size < 1 or page_size > 50:
		return _bad_request('page_size must be between 1 and 50.')

	paginator = Paginator(queryset, page_size)
	try:
		page_obj = paginator.page(page)
	except EmptyPage:
		page_obj = paginator.page(paginator.num_pages) if paginator.num_pages else []

	active_categories = list(
		Service.objects.filter(status=Service.Status.ACTIVE)
		.values_list('category', flat=True)
		.distinct()
		.order_by('category')
	)

	results = [_serialize_service(service) for service in page_obj]

	return JsonResponse(
		{
			'success': True,
			'data': results,
			'meta': {
				'page': page_obj.number if paginator.num_pages else 1,
				'page_size': page_size,
				'total_items': paginator.count,
				'total_pages': paginator.num_pages,
				'has_next': page_obj.has_next() if paginator.num_pages else False,
				'has_previous': page_obj.has_previous() if paginator.num_pages else False,
				'available_categories': active_categories,
				'filters': {
					'category': category_filter or None,
					'search': search or None,
				},
			},
		}
	)


def api_service_detail(request, slug):
	if request.method != 'GET':
		return _method_not_allowed()

	service = get_object_or_404(Service, slug=slug, status=Service.Status.ACTIVE)
	return JsonResponse({'success': True, 'data': _serialize_service(service, include_details=True)})
