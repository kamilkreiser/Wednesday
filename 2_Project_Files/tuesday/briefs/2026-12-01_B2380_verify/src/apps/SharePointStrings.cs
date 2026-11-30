namespace Datasec.Suite.Panel.Apps.SharePoint;

/// <summary>The keys of the texts only the SharePoint pages show.</summary>
internal enum SharePointText
{
    /// <summary>Before the search box.</summary>
    FindSite,

    /// <summary>The search button.</summary>
    Search,

    /// <summary>A site list with no sites.</summary>
    NoSites,

    /// <summary>The link back to the site list.</summary>
    AllSites,

    /// <summary>A site with no libraries.</summary>
    NoLibraries,

    /// <summary>The link back to a site's libraries.</summary>
    AllLibraries,

    /// <summary>The scan page's title.</summary>
    ScanTitle,

    /// <summary>Before the column fields of the scan page.</summary>
    ScanDetails,

    /// <summary>Beside a date column's field.</summary>
    DateHint,
}

/// <summary>The texts of the SharePoint pages: plain ASCII, English only, each encoded by the page that shows it.</summary>
internal static class SharePointStrings
{
    /// <summary>The text of one key.</summary>
    internal static string Get(SharePointText key) => key switch
    {
        SharePointText.FindSite => "Find a site:",
        SharePointText.Search => "Search",
        SharePointText.NoSites => "No sites found.",
        SharePointText.AllSites => "All sites",
        SharePointText.NoLibraries => "This site has no libraries.",
        SharePointText.AllLibraries => "All libraries",
        SharePointText.ScanTitle => "Scan to SharePoint",
        SharePointText.ScanDetails => "Details for the scan (optional):",
        SharePointText.DateHint => "(YYYY-MM-DD)",
        _ => throw new ArgumentOutOfRangeException(nameof(key)),
    };
}
