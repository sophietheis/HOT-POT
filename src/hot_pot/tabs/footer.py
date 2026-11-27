from dash import html

from hot_pot.utils.texts import t


def issue_footer():
    return html.P([t("misc.github_issue_prefix"),
                   html.A(t("misc.github_issue_link_text"),
                          target="_blank",
                          rel="noopener noreferrer",
                          href=t("misc.github_issue_url")),
                   t("misc.github_issue_suffix"),
                   ])
