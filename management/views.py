
from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.models import User
from django.views.decorators.http import require_POST

from .models import (
    Bed,
    WashingMachine,
    CleaningSchedule,
    Issue,
    Notification
)


def admin_required(user):
    return user.is_authenticated and user.is_staff


@user_passes_test(admin_required, login_url='login')
def guesthouse(request):
    return render(request, 'management/guesthouse.html')


@user_passes_test(admin_required, login_url='login')
def admin_dashboard(request):

    # USER STATISTICS
    total_users = User.objects.filter(
        is_staff=False
    ).count()

    active_users = User.objects.filter(
        is_staff=False,
        is_active=True
    ).count()

    # BED STATISTICS
    total_beds = Bed.objects.count()

    available_beds = Bed.objects.filter(
        status='Available'
    ).count()

    occupied_beds = Bed.objects.filter(
        status='Occupied'
    ).count()

    # WASHING MACHINE STATISTICS
    total_machines = WashingMachine.objects.count()

    available_machines = WashingMachine.objects.filter(
        status='Available'
    ).count()

    machines_in_use = WashingMachine.objects.filter(
        status='In Use'
    ).count()

    maintenance_machines = WashingMachine.objects.filter(
        status='Maintenance'
    ).count()

    # CLEANING STATISTICS
    pending_cleaning = CleaningSchedule.objects.filter(
        status='Pending'
    ).count()

    # ISSUE STATISTICS
    total_issues = Issue.objects.count()

    pending_issues = Issue.objects.exclude(
        status__in=['Resolved', 'Closed']
    ).count()

    resolved_issues = Issue.objects.filter(
        status='Resolved'
    ).count()

    closed_issues = Issue.objects.filter(
        status='Closed'
    ).count()

    # RECENT ISSUES
    recent_issues = Issue.objects.select_related(
        'reported_by'
    ).order_by('-reported_at')[:5]

    # UPCOMING CLEANING SCHEDULES
    upcoming_cleaning = CleaningSchedule.objects.filter(
        status='Pending'
    ).select_related(
        'assigned_to'
    ).order_by('cleaning_date')[:5]

    # WASHING MACHINE DETAILS
    machines = WashingMachine.objects.select_related(
        'current_user'
    )

    # ADMIN NOTIFICATIONS
    admin_notifications = Notification.objects.filter(
        recipient=request.user
    ).order_by('-created_at')[:20]

    # UNREAD NOTIFICATION COUNT
    admin_notification_count = Notification.objects.filter(
        recipient=request.user,
        is_read=False
    ).count()

    # DASHBOARD CONTEXT
    context = {

        'total_users': total_users,
        'active_users': active_users,

        'total_beds': total_beds,
        'available_beds': available_beds,
        'occupied_beds': occupied_beds,

        'total_machines': total_machines,
        'available_machines': available_machines,
        'machines_in_use': machines_in_use,
        'maintenance_machines': maintenance_machines,

        'pending_cleaning': pending_cleaning,

        'total_issues': total_issues,
        'pending_issues': pending_issues,
        'resolved_issues': resolved_issues,
        'closed_issues': closed_issues,

        'recent_issues': recent_issues,
        'upcoming_cleaning': upcoming_cleaning,
        'machines': machines,

        # NOTIFICATION DATA
        'admin_notifications': admin_notifications,
        'admin_notification_count': admin_notification_count,
    }

    return render(
        request,
        'management/admin_dashboard.html',
        context
    )


# MARK ADMIN NOTIFICATIONS AS READ
@user_passes_test(admin_required, login_url='login')
@require_POST
def mark_admin_notifications_read(request):

    Notification.objects.filter(
        recipient=request.user,
        is_read=False
    ).update(is_read=True)

    return JsonResponse({
        'success': True,
        'message': 'Notifications marked as read'
    })
