using System.Text;

namespace Datasec.Suite.Panel.Apps.Teams;

/// <summary>
/// A team's channels: the link back to the joined teams, each channel linking to its scan page, the More link of the next
/// page's cursor, and the links to the launcher and to sign-out.
/// </summary>
public static class ChannelsPage
{
    /// <summary>
    /// Renders one page of a team's channels. Every handle is checked before any text is built
    /// (<see cref="PanelRenderFailure.BadHandle"/>); more than <see cref="TeamsListPage.MaxEntries"/> channels is
    /// <see cref="PanelRenderFailure.TooManyEntries"/>.
    /// </summary>
    public static RenderedPage Render(ChannelsView view)
    {
        ArgumentNullException.ThrowIfNull(view);
        string team = PanelHtml.Handle(view.Team);
        string? next = view.Next is null ? null : PanelHtml.Handle(view.Next);
        foreach (ChannelView channel in view.Channels)
        {
            ArgumentNullException.ThrowIfNull(channel, nameof(view));
            PanelHtml.Handle(channel.Handle);
        }

        if (view.Channels.Count > TeamsListPage.MaxEntries)
        {
            throw new PanelRenderException(PanelRenderFailure.TooManyEntries);
        }

        StringBuilder b = new();
        b.Append("<p><a href=\"").Append(TeamsPaths.Joined).Append("\">")
            .Append(PanelHtml.Text(TeamsStrings.Get(TeamsText.AllTeams))).Append("</a></p>\n");
        if (view.Channels.Count == 0)
        {
            b.Append("<p>").Append(PanelHtml.Text(TeamsStrings.Get(TeamsText.NoChannels))).Append("</p>\n");
        }
        else
        {
            b.Append("<ul class=\"entries\">\n");
            foreach (ChannelView channel in view.Channels)
            {
                b.Append("<li><a href=\"").Append(TeamsPaths.Scan).Append("?team=").Append(team).Append("&amp;channel=")
                    .Append(PanelHtml.Handle(channel.Handle)).Append("\">").Append(PanelHtml.Text(PanelHtml.Shorten(channel.Name)))
                    .Append("</a></li>\n");
            }

            b.Append("</ul>\n");
        }

        if (next is not null)
        {
            b.Append("<p><a href=\"").Append(TeamsPaths.Channels).Append("?team=").Append(team).Append("&amp;page=").Append(next)
                .Append("\">").Append(PanelHtml.Text(PanelStrings.Get(PanelText.More))).Append("</a></p>\n");
        }

        TeamsListPage.AppendFooter(b);
        return PanelFrame.Render(PanelHtml.Text(PanelHtml.Shorten(view.Name)), b.ToString());
    }
}
