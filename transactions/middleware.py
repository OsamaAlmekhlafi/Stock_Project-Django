# from django.utils.translation import get_language

# class LanguageDirectionMiddleware:
#     def __init__(self, get_response):
#         self.get_response = get_response

#     def __call__(self, request):
#         # تحديد إذا كانت اللغة العربية (RTL)
#         if get_language() == 'ar':
#             request.is_rtl = True
#         else:
#             request.is_rtl = False

#         response = self.get_response(request)
#         return response
