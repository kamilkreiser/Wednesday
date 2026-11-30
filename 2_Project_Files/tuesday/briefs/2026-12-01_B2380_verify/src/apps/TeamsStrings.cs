namespace Datasec.Suite.Panel.Apps.Teams;

/// <summary>The keys of the texts only the Teams pages show.</summary>
internal enum TeamsText
{
    /// <summary>A user with no team.</summary>
    NoTeams,

    /// <summary>The link back to the joined teams.</summary>
    AllTeams,

    /// <summary>A team with no channel.</summary>
    NoChannels,

    /// <summary>The scan page's title.</summary>
    ScanTitle,

    /// <summary>The scan page's line about the channel message.</summary>
    ScanPosted,
}

/// <summary>The texts of the Teams pages: plain ASCII, English only, each encoded by the page that shows it.</summary>
internal static class TeamsStrings
{
    /// <summary>The text of one key.</summary>
    internal static string Get(TeamsText key) => key switch
    {
        TeamsText.NoTeams => "You are not a member of any team.",
        TeamsText.AllTeams => "All teams",
        TeamsText.NoChannels => "This team has no channels.",
        TeamsText.ScanTitle => "Scan to Teams",
        TeamsText.ScanPosted => "A message with the scan will be posted in the channel.",
        _ => throw new ArgumentOutOfRangeException(nameof(key)),
    };
}
