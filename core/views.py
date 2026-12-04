import markdown

from django.shortcuts import render, get_object_or_404
from .models import Workspace, Topic


def index(request):
    return render(request, 'core/index.html')


def documentation(request):
    workspaces = Workspace.objects.prefetch_related('topics')

    return render(request, 'core/documentation.html', {
        'workspaces': workspaces,
    })


def topic_detail(request, workspace_slug, topic_slug):

    topic = get_object_or_404(
        Topic,
        workspace__slug=workspace_slug,
        slug=topic_slug
    )

    content_html = markdown.markdown(
        topic.content,
        extensions=[
            'fenced_code',
            'tables',
            'toc',
        ]
    )

    print("========== RAW MARKDOWN ==========")
    print(topic.content[:200])

    print("========== CONVERTED HTML ==========")
    print(content_html[:500])

    return render(request, 'core/topic_detail.html', {
    'topic': topic,
    'content_html': content_html,

    # Sidebar active states
    'workspaces': Workspace.objects.prefetch_related('topics').all(),
    'active_workspace': topic.workspace,
    'active_topic': topic,
})