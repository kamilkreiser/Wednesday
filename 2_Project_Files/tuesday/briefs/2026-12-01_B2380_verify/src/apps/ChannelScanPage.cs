using System.Text;

namespace Datasec.Suite.Panel.Apps.Teams;

/// <summary>
/// The scan page of a channel: the team and the channel the scan goes to, the line that a message is posted, one POST form
/// with the handles and the form key, and a Cancel link back to the team's channels.
/// </summary>
public static class ChannelScanPage
{
    /// <summary>
    /// Renders the scan page of a channel. The handles and the form key are checked before any text is built
    /// (<see cref="PanelRenderFailure.BadHandle"/>).
    /// </summary>
    public static RenderedPage Render(ChannelScanView view, string key)
    {
        ArgumentNullException.ThrowIfNull(view);
        string team = PanelHtml.Handle(view.Team);
        string channel = PanelHtml.Handle(view.Channel);
        string k = PanelHtml.Handle(key);
        StringBuilder b = new();
        b.Append("<p>").Append(PanelHtml.Text(PanelStrings.Get(PanelText.ScanSavedIn))).Append(" <span>")
            .Append(PanelHtml.Text(PanelHtml.Shorten(view.TeamName))).Append("</span> <span>")
            .Append(PanelHtml.Text(PanelHtml.Shorten(view.ChannelName))).Append("</span></p>\n");
        b.Append("<p>").Append(PanelHtml.Text(TeamsStrings.Get(TeamsText.ScanPosted))).Append("</p>\n");
        b.Append("<form method=\"post\" action=\"").Append(TeamsPaths.Scan).Append("\">\n");
        b.Append("<input type=\"hidden\" name=\"team\" value=\"").Append(team).Append("\">\n");
        b.Append("<input type=\"hidden\" name=\"channel\" value=\"").Append(channel).Append("\">\n");
        b.Append("<input type=\"hidden\" name=\"key\" value=\"").Append(k).Append("\">\n");
        b.Append("<button type=\"submit\">").Append(PanelHtml.Text(PanelStrings.Get(PanelText.ScanStart))).Append("</button>\n");
        b.Append("</form>\n");
        b.Append("<p><a href=\"").Append(TeamsPaths.Channels).Append("?team=").Append(team).Append("\">")
            .Append(PanelHtml.Text(PanelStrings.Get(PanelText.Cancel))).Append("</a></p>\n");
        return PanelFrame.Render(PanelHtml.Text(TeamsStrings.Get(TeamsText.ScanTitle)), b.ToString());
    }
}
