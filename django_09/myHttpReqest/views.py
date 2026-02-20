from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def meta(request):
    meta_info = request.META
    meta_info_str = "<br>".join([f"{key}: {value}" for key, value in meta_info.items()])
    return HttpResponse(f"<h1>Request META Information</h1><p>{meta_info_str}</p>")


def homePageView(request):
    try:
        browser = request.META['HTTP_USER_AGENT']
        if 'Chrome' in browser:
            browser = 'Google Chrome'
        elif 'Firefox' in browser:
            browser = 'Mozilla Firefox'
        elif 'Safari' in browser and 'Chrome' not in browser:
            browser = 'Apple Safari'
        elif 'Edge' in browser:
            browser = 'Microsoft Edge'
        elif 'Opera' in browser or 'OPR' in browser:
            browser = 'Opera'
        else:
            browser = 'Unknown Browser'
    except Exception as e:
        browser = 'unknown'
    return HttpResponse("Hello , Your Browser is : " + browser)


def home(request):
    print('printing request:',request)
    print('printing request path:',request.path)
    print('printing request get_full_path:',request.get_full_path())
    print("print host:",request.get_host())
    return HttpResponse("Hello, World!<br/>Welcome to Django HttpRequest demo. at path: " + request.path + "<br/>Full path: " + request.get_full_path() + "<br/>Host: " + request.get_host() + "<br/>Method: " + request.method + "<br/>Headers: " + str(request.headers) + "<br/>GET parameters: " + str(request.GET) + "<br/>POST parameters: " + str(request.POST) + "<br/>Cookies: " + str(request.COOKIES) + "<br/>Files: " + str(request.FILES) + "<br/>User: " + str(request.user) + "<br/>Is secure: " + str(request.is_secure()) + '<br/> HTTP_USER_AGENT: ' + request.META.get('HTTP_USER_AGENT', 'unknown') + '<br/> HTTP_ACCEPT: ' + request.META.get('HTTP_ACCEPT', 'unknown') + '<br/> HTTP_ACCEPT_LANGUAGE: ' + request.META.get('HTTP_ACCEPT_LANGUAGE', 'unknown') + '<br/> HTTP_ACCEPT_ENCODING: ' + request.META.get('HTTP_ACCEPT_ENCODING', 'unknown') + '<br/> HTTP_CONNECTION: ' + request.META.get('HTTP_CONNECTION', 'unknown') + '<br/> HTTP_UPGRADE_INSECURE_REQUESTS: ' + request.META.get('HTTP_UPGRADE_INSECURE_REQUESTS', 'unknown') + '<br/> HTTP_CACHE_CONTROL: ' + request.META.get('HTTP_CACHE_CONTROL', 'unknown') + '<br/> HTTP_PRAGMA: ' + request.META.get('HTTP_PRAGMA', 'unknown') + '<br/> HTTP_REFERER: ' + request.META.get('HTTP_REFERER', 'unknown') + '<br/> HTTP_ORIGIN: ' + request.META.get('HTTP_ORIGIN', 'unknown') + '<br/> HTTP_DNT: ' + request.META.get('HTTP_DNT', 'unknown') + '<br/> HTTP_TE: ' + request.META.get('HTTP_TE', 'unknown') + '<br/> HTTP_TRAILER: ' + request.META.get('HTTP_TRAILER', 'unknown') + '<br/> HTTP_TRANSFER_ENCODING: ' + request.META.get('HTTP_TRANSFER_ENCODING', 'unknown') + '<br/> HTTP_UPGRADE: ' + request.META.get('HTTP_UPGRADE', 'unknown') + '<br/> HTTP_VIA: ' + request.META.get('HTTP_VIA', 'unknown') + '<br/> HTTP_WARNING: ' + request.META.get('HTTP_WARNING', 'unknown'))