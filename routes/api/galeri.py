from flask import Blueprint, request, jsonify

# Blueprint untuk API
api_bp = Blueprint('api', __name__)

# Reuse data dummy dari route web agar konsisten
try:
	from routes.web.galeri import data_batik
except Exception:
	# Fallback kalau import gagal (mis. saat testing terpisah)
	data_batik = []


@api_bp.route('/list-batik', methods=['GET'])
def list_batik():
	"""Endpoint API: GET /api/list-batik

	Query params:
	  - page: int (default 1)
	  - q: string (optional, untuk pencarian pada 'nama' dan 'makna')
	  - per_page: int (default 5)
	"""
	page = request.args.get('page', 1, type=int)
	search_query = request.args.get('q', '', type=str)
	per_page = request.args.get('per_page', 5, type=int)

	# Filter data berdasarkan pencarian (case-insensitive)
	if search_query:
		filtered = [
			b for b in data_batik
			if search_query.lower() in b.get('nama', '').lower()
			or search_query.lower() in b.get('makna', '').lower()
		]
	else:
		filtered = data_batik

	total_items = len(filtered)
	total_pages = (total_items + per_page - 1) // per_page if per_page > 0 else 0

	# Pagination slice
	start = max((page - 1), 0) * per_page
	end = start + per_page
	items = filtered[start:end]

	start_index = start + 1 if total_items > 0 else 0
	end_index = min(end, total_items)

	return jsonify({
		'status': 'success',
		'data': items,
		'pagination': {
			'page': page,
			'per_page': per_page,
			'total_pages': total_pages,
			'total_items': total_items,
			'showing_from': start_index,
			'showing_to': end_index,
			'query': search_query,
		}
	})

