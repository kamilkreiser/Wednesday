using System.Text;

namespace Datasec.Suite.Panel.Apps.Teams;

/// <summary>
/// The teams the user has joined: each team links to its channels, the More link of the next page's cursor, and the links
/// to the launcher and to sign-out.
/// </summary>
public static class TeamsListPage
{
    /// <summary>The most entries one Teams page shows; the host pages through the rest with the cursor.</summary>
    public const int MaxEntries = 25;

    /// <summary>
    /// Renders one page of teams. Every handle is checked before any text is built
    /// (<see cref="PanelRenderFailure.BadHandle"/>); more than <see cref="MaxEntries"/> teams is
    /// <see cref="PanelRenderFailure.TooManyEntries"/>.
    /// </summary>
    public static RenderedPage Render(TeamsView view)
    {
        ArgumentNullException.ThrowIfNull(view);
        string? next = view.Next is null ? null : PanelHtml.Handle(view.Next);
        foreach (TeamView team in view.Teams)
        {
            ArgumentNullException.ThrowIfNull(team, nameof(view));
            PanelHtml.Handle(team.Handle);
        }

        if (view.Teams.Count > MaxEntries)
        {
            throw new PanelRenderException(PanelRenderFailure.TooManyEntries);
        }

        StringBuilder b = new();
        if (view.Teams.Count == 0)
        {
            b.Append("<p>").Append(PanelHtml.Text(TeamsStrings.Get(TeamsText.NoTeams))).Append("</p>\n");
        }
        else
        {
            b.Append("<ul class=\"entries\">\n");
            foreach (TeamView team in view.Teams)
            {
                b.Append("<li><a href=\"").Append(TeamsPaths.Channels).Append("?team=").Append(PanelHtml.Handle(team.Handle))
                    .Append("\">").Append(PanelHtml.Text(PanelHtml.Shorten(team.Name))).Append("</a></li>\n");
            }

            b.Append("</ul>\n");
        }

        if (next is not null)
        {
            b.Append("<p><a href=\"").Append(TeamsPaths.Joined).Append("?page=").Append(next).Append("\">")
                .Append(PanelHtml.Text(PanelStrings.Get(PanelText.More))).Append("</a></p>\n");
        }

        AppendFooter(b);
        return PanelFrame.Render(PanelHtml.Text(PanelStrings.Get(PanelText.AppTeams)), b.ToString());
    }

    /// <summary>The last line of every Teams list page: the launcher and sign-out links.</summary>
    internal static void AppendFooter(StringBuilder b)
    {
        b.Append("<p><a href=\"").Append(PanelPaths.Apps).Append("\">").Append(PanelHtml.Text(PanelStrings.Get(PanelText.Apps)))
            .Append("</a> <a href=\"").Append(PanelPaths.SignOut).Append("\">")
            .Append(PanelHtml.Text(PanelStrings.Get(PanelText.SignOut))).Append("</a></p>\n");
    }
}
