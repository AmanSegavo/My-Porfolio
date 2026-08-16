import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .engine import PortfolioAIEngine
from .rag_engine import LocalRAGEngine

@csrf_exempt
def api_chat(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body.decode('utf-8'))
            user_msg = data.get('message', '').strip()
            if not user_msg:
                return JsonResponse({'status': 'error', 'message': 'Pesan tidak boleh kosong.'}, status=400)
            
            # Execute Live RAG + Online LLM
            rag_engine = LocalRAGEngine.get_instance()
            rag_result = rag_engine.answer_with_rag(user_msg)
            
            return JsonResponse(rag_result)
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=500)
    return JsonResponse({'status': 'error', 'message': 'Hanya menerima request POST.'}, status=405)

@csrf_exempt
def api_solve_grid(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body.decode('utf-8'))
            grid = data.get('grid', [])
            operation = data.get('operation', 'auto')
            if not grid:
                return JsonResponse({'status': 'error', 'message': 'Matriks grid tidak boleh kosong.'}, status=400)
            
            result = PortfolioAIEngine.solve_grid_task(grid, operation)
            return JsonResponse(result)
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=500)
    return JsonResponse({'status': 'error', 'message': 'Hanya menerima request POST.'}, status=405)

def api_rag_status(request):
    rag = LocalRAGEngine.get_instance()
    return JsonResponse({
        'status': 'active',
        'indexed_files': rag.indexed_files_count,
        'total_chunks': len(rag.chunks),
        'last_indexed': rag.last_indexed_time,
        'provider': rag.provider,
        'model_name': rag.model_name,
        'has_api_key': bool(rag.api_key),
        'scan_directories': rag.SCAN_DIRECTORIES
    })

@csrf_exempt
def api_rag_reindex(request):
    rag = LocalRAGEngine.get_instance()
    rag.reindex()
    return JsonResponse({
        'status': 'success',
        'message': 'Seluruh dokumen lokal berhasil dipindai dan diindeks ulang ke sistem RAG.',
        'indexed_files': rag.indexed_files_count,
        'total_chunks': len(rag.chunks),
        'last_indexed': rag.last_indexed_time
    })

@csrf_exempt
def api_set_config(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body.decode('utf-8'))
            provider = data.get('provider', 'gemini')
            api_key = data.get('api_key', '')
            model_name = data.get('model_name', '')
            
            rag = LocalRAGEngine.get_instance()
            rag.save_config(provider, api_key, model_name)
            
            return JsonResponse({
                'status': 'success',
                'message': 'Pengaturan model AI dan koneksi online berhasil disimpan.',
                'provider': rag.provider,
                'has_api_key': bool(rag.api_key),
                'model_name': rag.model_name
            })
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=500)
    return JsonResponse({'status': 'error', 'message': 'Hanya menerima request POST.'}, status=405)