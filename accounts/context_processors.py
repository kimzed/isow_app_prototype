from accounts.models import ROLE_COLORS


def role_colors(request) -> dict:
    if not request.user.is_authenticated:
        return {"nav_color": "bg-gray-800", "badge_color": "", "role_label": ""}

    colors = ROLE_COLORS.get(request.user.role, ROLE_COLORS["student"])
    return {
        "nav_color": colors["nav"],
        "badge_color": colors["badge"],
        "role_label": request.user.get_role_display(),
    }
