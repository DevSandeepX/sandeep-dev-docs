from .models import Workspace


def documentation_sidebar(request):
    workspaces = Workspace.objects.prefetch_related(
        'topics'
    ).all()

    return {
        'workspaces': workspaces,
    }