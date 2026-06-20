import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import Reporter, Issue, CriticalIssue, LowPriorityIssue

REPORTERS_FILE = "reporters.json"
ISSUES_FILE = "issues.json"


def read_json(file_name):
    with open(file_name, "r") as file:
        return json.load(file)


def write_json(file_name, data):
    with open(file_name, "w") as file:
        json.dump(data, file, indent=4)


@csrf_exempt
def reporters(request):

    if request.method == "POST":
        try:
            data = json.loads(request.body)

            reporter = Reporter(
                id=data.get("id"),
                name=data.get("name"),
                email=data.get("email"),
                team=data.get("team"),
            )

            reporter.validate()

            reporters = read_json(REPORTERS_FILE)
            reporters.append(reporter.to_dict())
            write_json(REPORTERS_FILE, reporters)

            return JsonResponse(reporter.to_dict(), status=201)

        except ValueError as e:
            return JsonResponse({"error": str(e)}, status=400)

    elif request.method == "GET":

        reporter_id = request.GET.get("id")
        reporters = read_json(REPORTERS_FILE)

        if reporter_id:
            for reporter in reporters:
                if reporter["id"] == int(reporter_id):
                    return JsonResponse(reporter, status=200)

            return JsonResponse(
                {"error": "Reporter not found"},
                status=404
            )

        return JsonResponse(reporters, safe=False, status=200)

    return JsonResponse(
        {"error": "Method not allowed"},
        status=405
    )


@csrf_exempt
def issues(request):

    if request.method == "POST":
        try:
            data = json.loads(request.body)

            if data["priority"] == "critical":
                issue = CriticalIssue(
                    data["id"],
                    data["title"],
                    data["description"],
                    data["status"],
                    data["priority"],
                    data["reporter_id"],
                )

            elif data["priority"] == "low":
                issue = LowPriorityIssue(
                    data["id"],
                    data["title"],
                    data["description"],
                    data["status"],
                    data["priority"],
                    data["reporter_id"],
                )

            else:
                issue = Issue(
                    data["id"],
                    data["title"],
                    data["description"],
                    data["status"],
                    data["priority"],
                    data["reporter_id"],
                )

            issue.validate()

            issues = read_json(ISSUES_FILE)
            issues.append(issue.to_dict())
            write_json(ISSUES_FILE, issues)

            response = issue.to_dict()
            response["message"] = issue.describe()

            return JsonResponse(response, status=201)

        except ValueError as e:
            return JsonResponse({"error": str(e)}, status=400)

    elif request.method == "GET":

        issues = read_json(ISSUES_FILE)

        issue_id = request.GET.get("id")

        if issue_id:
            for issue in issues:
                if issue["id"] == int(issue_id):
                    return JsonResponse(issue, status=200)

            return JsonResponse(
                {"error": "Issue not found"},
                status=404
            )

        status = request.GET.get("status")

        if status:
            filtered = []

            for issue in issues:
                if issue["status"] == status:
                    filtered.append(issue)

            return JsonResponse(filtered, safe=False)

        return JsonResponse(issues, safe=False)

    return JsonResponse(
        {"error": "Method not allowed"},
        status=405
    )

