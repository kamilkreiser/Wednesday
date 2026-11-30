namespace Datasec.Suite.Panel.Apps.Teams;

/// <summary>
/// Every address a Teams page links to or posts to, each a path of the server under <c>/panel/teams/</c>. The query names
/// are <c>team</c>, <c>channel</c> and <c>page</c>; the form field names are <c>team</c>, <c>channel</c> and <c>key</c>.
/// </summary>
public static class TeamsPaths
{
    /// <summary>The teams the user has joined.</summary>
    public const string Joined = "/panel/teams/joined";

    /// <summary>A team's channels.</summary>
    public const string Channels = "/panel/teams/channels";

    /// <summary>The scan page of a channel (a link) and the scan itself (a POST).</summary>
    public const string Scan = "/panel/teams/scan";
}
