using System.Text;

namespace Datasec.Suite.Panel.Apps.SharePoint;

/// <summary>
/// A library folder: the link up (to the site's libraries at the library's root, else to the parent folder), the scan
/// link, the items (a folder links to its page, anything else is text), the More link of the next page's cursor, and the
/// links to the launcher and to sign-out. No item is printable here.
/// </summary>
public static class LibraryFolderPage
{
    /// <summary>
    /// Renders one page of a library folder. Every handle is checked before any text is built
    /// (<see cref="PanelRenderFailure.BadHandle"/>); more than <see cref="SitesPage.MaxEntries"/> items is
    /// <see cref="PanelRenderFailure.TooManyEntries"/>.
    /// </summary>
    public static RenderedPage Render(LibraryFolderView view)
    {
        ArgumentNullException.ThrowIfNull(view);
        string site = PanelHtml.Handle(view.Site);
        string library = PanelHtml.Handle(view.Library);
        string? folder = view.Folder is null ? null : PanelHtml.Handle(view.Folder);
        string? up = view.Up is null ? null : PanelHtml.Handle(view.Up);
        string? next = view.Next is null ? null : PanelHtml.Handle(view.Next);
        foreach (LibraryItemView item in view.Items)
        {
            ArgumentNullException.ThrowIfNull(item, nameof(view));
            PanelHtml.Handle(item.Handle);
        }

        if (view.Items.Count > SitesPage.MaxEntries)
        {
            throw new PanelRenderException(PanelRenderFailure.TooManyEntries);
        }

        StringBuilder b = new();
        if (folder is null)
        {
            b.Append("<p><a href=\"").Append(SharePointPaths.Libraries).Append("?site=").Append(site).Append("\">")
                .Append(PanelHtml.Text(SharePointStrings.Get(SharePointText.AllLibraries))).Append("</a></p>\n");
        }
        else
        {
            b.Append("<p><a href=\"").Append(Address(site, library, up, null)).Append("\">")
                .Append(PanelHtml.Text(PanelStrings.Get(PanelText.UpOneFolder))).Append("</a></p>\n");
        }

        b.Append("<p><a href=\"").Append(ScanAddress(site, library, folder)).Append("\">")
            .Append(PanelHtml.Text(PanelStrings.Get(PanelText.ScanHere))).Append("</a></p>\n");
        if (view.Items.Count == 0)
        {
            b.Append("<p>").Append(PanelHtml.Text(PanelStrings.Get(PanelText.FolderEmpty))).Append("</p>\n");
        }
        else
        {
            b.Append("<ul class=\"entries\">\n");
            foreach (LibraryItemView item in view.Items)
            {
                string label = PanelHtml.Text(PanelHtml.Shorten(item.Name));
                if (item.Kind == SharePointItemKind.Folder)
                {
                    b.Append("<li><a href=\"").Append(Address(site, library, PanelHtml.Handle(item.Handle), null)).Append("\">")
                        .Append(label).Append("</a> <span>").Append(PanelHtml.Text(PanelStrings.Get(PanelText.KindFolder)))
                        .Append("</span></li>\n");
                }
                else if (item.Kind == SharePointItemKind.File)
                {
                    b.Append("<li><span>").Append(label).Append("</span> <span>")
                        .Append(PanelHtml.Text(PanelStrings.Get(PanelText.KindFile))).Append("</span></li>\n");
                }
                else
                {
                    b.Append("<li><span>").Append(label).Append("</span></li>\n");
                }
            }

            b.Append("</ul>\n");
        }

        if (next is not null)
        {
            b.Append("<p><a href=\"").Append(Address(site, library, folder, next)).Append("\">")
                .Append(PanelHtml.Text(PanelStrings.Get(PanelText.More))).Append("</a></p>\n");
        }

        SitesPage.AppendFooter(b);
        return PanelFrame.Render(PanelHtml.Text(PanelHtml.Shorten(view.Name)), b.ToString());
    }

    /// <summary>A folder page's address: the library's root without a folder, a folder by its handle, a later page by its cursor.</summary>
    internal static string Address(string site, string library, string? folder, string? page)
    {
        StringBuilder b = new(SharePointPaths.Folder);
        b.Append("?site=").Append(site).Append("&amp;library=").Append(library);
        if (folder is not null)
        {
            b.Append("&amp;folder=").Append(folder);
        }

        if (page is not null)
        {
            b.Append("&amp;page=").Append(page);
        }

        return b.ToString();
    }

    /// <summary>The scan page's address of a folder (the library's root without a folder).</summary>
    internal static string ScanAddress(string site, string library, string? folder)
    {
        StringBuilder b = new(SharePointPaths.Scan);
        b.Append("?site=").Append(site).Append("&amp;library=").Append(library);
        if (folder is not null)
        {
            b.Append("&amp;folder=").Append(folder);
        }

        return b.ToString();
    }
}
