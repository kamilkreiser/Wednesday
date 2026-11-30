namespace Datasec.Suite.Panel.Apps.SharePoint;

/// <summary>What an item of a library folder is (the SharePoint module's <c>LibraryItemKind</c>, mirrored).</summary>
public enum SharePointItemKind
{
    /// <summary>A folder: its line links to its own folder page.</summary>
    Folder,

    /// <summary>A document: shown as text.</summary>
    File,

    /// <summary>Anything else: shown as text only.</summary>
    Other,
}

/// <summary>The kinds of column the scan page offers (the SharePoint module's <c>ColumnKind</c>, mirrored).</summary>
public enum SharePointColumnKind
{
    /// <summary>A text column.</summary>
    Text,

    /// <summary>A number column.</summary>
    Number,

    /// <summary>A currency column.</summary>
    Currency,

    /// <summary>A yes/no column.</summary>
    Boolean,

    /// <summary>A date, or date and time, column.</summary>
    DateTime,
}

/// <summary>One site of a site list: the host's handle and its name. <see cref="ToString"/> holds no value.</summary>
public sealed class SiteView
{
    /// <summary>One site. The handle is checked when a page renders it.</summary>
    public SiteView(string handle, string name)
    {
        ArgumentNullException.ThrowIfNull(name);
        Handle = handle;
        Name = name;
    }

    /// <summary>The host's handle for the site (never a site id).</summary>
    public string Handle { get; }

    /// <summary>The site's name as the user sees it.</summary>
    public string Name { get; }

    /// <summary>No value.</summary>
    public override string ToString() => "site";
}

/// <summary>One page of the site list: the typed search text (null when none), the sites and the next page's cursor.</summary>
public sealed class SitesView
{
    /// <summary>One page of sites. The handles are checked when the page renders them.</summary>
    public SitesView(string? query, IReadOnlyList<SiteView> sites, string? next)
    {
        ArgumentNullException.ThrowIfNull(sites);
        Query = query;
        Sites = sites;
        Next = next;
    }

    internal string? Query { get; }

    internal IReadOnlyList<SiteView> Sites { get; }

    internal string? Next { get; }
}

/// <summary>One document library of a site: the host's handle and its name. <see cref="ToString"/> holds no value.</summary>
public sealed class LibraryView
{
    /// <summary>One library. The handle is checked when a page renders it.</summary>
    public LibraryView(string handle, string name)
    {
        ArgumentNullException.ThrowIfNull(name);
        Handle = handle;
        Name = name;
    }

    /// <summary>The host's handle for the library (never a drive id).</summary>
    public string Handle { get; }

    /// <summary>The library's name as the user sees it.</summary>
    public string Name { get; }

    /// <summary>No value.</summary>
    public override string ToString() => "library";
}

/// <summary>One page of a site's libraries: the site's handle and name, the libraries and the next page's cursor.</summary>
public sealed class LibrariesView
{
    /// <summary>One page of libraries. The handles are checked when the page renders them.</summary>
    public LibrariesView(string site, string name, IReadOnlyList<LibraryView> libraries, string? next)
    {
        ArgumentNullException.ThrowIfNull(name);
        ArgumentNullException.ThrowIfNull(libraries);
        Site = site;
        Name = name;
        Libraries = libraries;
        Next = next;
    }

    internal string Site { get; }

    internal string Name { get; }

    internal IReadOnlyList<LibraryView> Libraries { get; }

    internal string? Next { get; }
}

/// <summary>One item of a library folder: the host's handle, its name and its kind. <see cref="ToString"/> holds the kind only.</summary>
public sealed class LibraryItemView
{
    /// <summary>One item. The handle is checked when a page renders it.</summary>
    public LibraryItemView(string handle, string name, SharePointItemKind kind)
    {
        ArgumentNullException.ThrowIfNull(name);
        Handle = handle;
        Name = name;
        Kind = kind;
    }

    /// <summary>The host's handle for the item (never an item id).</summary>
    public string Handle { get; }

    /// <summary>The item's name as the user sees it.</summary>
    public string Name { get; }

    /// <summary>Folder, document or other.</summary>
    public SharePointItemKind Kind { get; }

    /// <summary>The kind only.</summary>
    public override string ToString() => Kind.ToString();
}

/// <summary>
/// One page of a library folder: the site's and the library's handles, the folder's handle (null at the library's root),
/// the name shown as the title (the folder's, or the library's at the root), the items, the next page's cursor and the
/// parent folder's handle (null when the parent is the library's root).
/// </summary>
public sealed class LibraryFolderView
{
    /// <summary>One page of a folder. The handles are checked when the page renders them.</summary>
    public LibraryFolderView(string site, string library, string? folder, string name, IReadOnlyList<LibraryItemView> items, string? next, string? up)
    {
        ArgumentNullException.ThrowIfNull(name);
        ArgumentNullException.ThrowIfNull(items);
        Site = site;
        Library = library;
        Folder = folder;
        Name = name;
        Items = items;
        Next = next;
        Up = up;
    }

    internal string Site { get; }

    internal string Library { get; }

    internal string? Folder { get; }

    internal string Name { get; }

    internal IReadOnlyList<LibraryItemView> Items { get; }

    internal string? Next { get; }

    internal string? Up { get; }
}

/// <summary>One column the scan page offers: the host's handle for its form field, its name and its kind.</summary>
public sealed class ColumnField
{
    /// <summary>One column. The field handle is checked when a page renders it.</summary>
    public ColumnField(string field, string name, SharePointColumnKind kind)
    {
        ArgumentNullException.ThrowIfNull(name);
        Field = field;
        Name = name;
        Kind = kind;
    }

    /// <summary>The host's handle for the column's form field (never a column name).</summary>
    public string Field { get; }

    /// <summary>The column's display name.</summary>
    public string Name { get; }

    /// <summary>The column's kind.</summary>
    public SharePointColumnKind Kind { get; }

    /// <summary>The kind only.</summary>
    public override string ToString() => Kind.ToString();
}

/// <summary>The scan page of a library folder: the handles, the name shown and the columns offered.</summary>
public sealed class LibraryScanView
{
    /// <summary>One scan page. The handles are checked when the page renders them.</summary>
    public LibraryScanView(string site, string library, string? folder, string name, IReadOnlyList<ColumnField> columns)
    {
        ArgumentNullException.ThrowIfNull(name);
        ArgumentNullException.ThrowIfNull(columns);
        Site = site;
        Library = library;
        Folder = folder;
        Name = name;
        Columns = columns;
    }

    internal string Site { get; }

    internal string Library { get; }

    internal string? Folder { get; }

    internal string Name { get; }

    internal IReadOnlyList<ColumnField> Columns { get; }
}
