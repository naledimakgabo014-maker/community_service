from django.shortcuts import render

def report_issue(request):
    return render(request, 'report_form.html')

def my_reports(request):
    return render(request, 'my_reports.html')
