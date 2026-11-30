namespace Datasec.Suite.Panel.Apps.SharePoint;

/// <summary>
/// Every address a SharePoint page links to or posts to, each a path of the server under <c>/panel/sharepoint/</c>. The
/// query names are <c>q</c>, <c>site</c>, <c>library</c>, <c>folder</c> and <c>page</c>; the form field names are
/// <c>site</c>, <c>library</c>, <c>folder</c>, <c>key</c> and <c>col-</c> followed by a column's field handle.
/// </summary>
public static class SharePointPaths
{
    /// <summary>The site list and its search (a GET form).</summary>
    public const string Sites = "/panel/sharepoint/sites";

    /// <summary>A site's document libraries.</summary>
    public const string Libraries = "/panel/sharepoint/libraries";

    /// <summary>A library folder; the library's root without a folder.</summary>
    public const string Folder = "/panel/sharepoint/folder";

    /// <summary>The scan page (a link) and the scan itself (a POST).</summary>
    public const string Scan = "/panel/sharepoint/scan";

    /// <summary>The prefix of a column's form field name.</summary>
    public const string ColumnFieldPrefix = "col-";
}
