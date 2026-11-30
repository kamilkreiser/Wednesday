using Datasec.Suite.Panel.Apps.Teams;
using Xunit;

namespace Datasec.Suite.Panel.Teams.Tests;

/// <summary>Each place a Teams list page shows a name cuts a long one to 77 characters and three dots.</summary>
public class TeamsNameCutTests
{
    /// <summary>The joined teams: a long team name is cut in its link.</summary>
    [Fact]
    public void TN01_a_long_team_name_is_cut_on_the_joined_teams_page()
    {
        string html = TeamsListPage.Render(new TeamsView([new TeamView("T1", new string('t', 200))], null)).Html;
        Assert.Contains("<li><a href=\"/panel/teams/channels?team=T1\">" + new string('t', 77) + "...</a></li>\n", html, StringComparison.Ordinal);
        Assert.DoesNotContain(new string('t', 78), html, StringComparison.Ordinal);
    }

    /// <summary>A team's channels: a long channel name is cut in its link, and a long team name is cut in the title.</summary>
    [Fact]
    public void TN02_a_long_channel_name_and_a_long_title_are_cut_on_the_channels_page()
    {
        string html = ChannelsPage.Render(new ChannelsView("T1", new string('n', 200), [new ChannelView("C1", new string('c', 200))], null)).Html;
        Assert.Contains("<li><a href=\"/panel/teams/scan?team=T1&amp;channel=C1\">" + new string('c', 77) + "...</a></li>\n", html, StringComparison.Ordinal);
        Assert.Contains("<title>" + new string('n', 77) + "...</title>", html, StringComparison.Ordinal);
        Assert.Contains("<h1>" + new string('n', 77) + "...</h1>", html, StringComparison.Ordinal);
        Assert.DoesNotContain(new string('c', 78), html, StringComparison.Ordinal);
        Assert.DoesNotContain(new string('n', 78), html, StringComparison.Ordinal);
    }
}
