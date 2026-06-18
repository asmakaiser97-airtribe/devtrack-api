import json
import os
from django.conf import settings

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse



from .models import (
    Reporter,
    Issue,
    CriticalIssue,
    LowPriorityIssue
)

REPORTERS_FILE = os.path.join(settings.BASE_DIR, 'reporters.json')
ISSUES_FILE = os.path.join(settings.BASE_DIR, 'issues.json')

def home(request):
    return HttpResponse("DevTrack API Running")

@csrf_exempt
def reporters(request):

    if request.method == 'POST':

        try:

            data = json.loads(request.body)

            reporter = Reporter(
                data['id'],
                data['name'],
                data['email'],
                data['team']
            )

            reporter.validate()

            with open(REPORTERS_FILE, 'r') as f:
                reporters_list = json.load(f)

            reporters_list.append(reporter.to_dict())

            with open(REPORTERS_FILE, 'w') as f:
                json.dump(reporters_list, f, indent=4)

            return JsonResponse(
                reporter.to_dict(),
                status=201
            )

        except ValueError as e:

            return JsonResponse(
                {'error': str(e)},
                status=400
            )

    elif request.method == 'GET':

        reporter_id = request.GET.get('id')

        with open(REPORTERS_FILE, 'r') as f:
            reporters_list = json.load(f)

        if reporter_id:

            reporter_id = int(reporter_id)

            for reporter in reporters_list:

                if reporter['id'] == reporter_id:
                    return JsonResponse(
                        reporter,
                        safe=False
                    )

            return JsonResponse(
                {'error': 'Reporter not found'},
                status=404
            )

        return JsonResponse(
            reporters_list,
            safe=False
        )

@csrf_exempt
def issues(request):

    if request.method == 'POST':

        try:

            data = json.loads(request.body)

            if data['priority'] == 'critical':

                issue = CriticalIssue(
                    data['id'],
                    data['title'],
                    data['description'],
                    data['status'],
                    data['priority'],
                    data['reporter_id']
                )

            elif data['priority'] == 'low':

                issue = LowPriorityIssue(
                    data['id'],
                    data['title'],
                    data['description'],
                    data['status'],
                    data['priority'],
                    data['reporter_id']
                )

            else:

                issue = Issue(
                    data['id'],
                    data['title'],
                    data['description'],
                    data['status'],
                    data['priority'],
                    data['reporter_id']
                )

            issue.validate()

            with open(ISSUES_FILE, 'r') as f:
                issues_list = json.load(f)

            issues_list.append(issue.to_dict())

            with open(ISSUES_FILE, 'w') as f:
                json.dump(issues_list, f, indent=4)

            response = issue.to_dict()

            response['message'] = issue.describe()

            return JsonResponse(
                response,
                status=201
            )

        except ValueError as e:

            return JsonResponse(
                {'error': str(e)},
                status=400
            )

    elif request.method == 'GET':

        issue_id = request.GET.get('id')
        status_filter = request.GET.get('status')

        with open(ISSUES_FILE, 'r') as f:
            issues_list = json.load(f)

        if issue_id:

            issue_id = int(issue_id)

            for issue in issues_list:

                if issue['id'] == issue_id:

                    return JsonResponse(
                        issue,
                        safe=False
                    )

            return JsonResponse(
                {'error': 'Issue not found'},
                status=404
            )

        if status_filter:

            filtered = []

            for issue in issues_list:

                if issue['status'] == status_filter:
                    filtered.append(issue)

            return JsonResponse(
                filtered,
                safe=False
            )

        return JsonResponse(
            issues_list,
            safe=False
        )