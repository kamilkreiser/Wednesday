using System.Text;

namespace Datasec.Suite.Panel.Apps.SharePoint;

/// <summary>
/// A site's document libraries: the link back to the site list, the libraries (each links to its root folder), the More
/// link of the next page's cursor, and the links to the launcher and to sign-out.
/// </summary>
public static class LibrariesPage
{
    /// <summary>
    /// Renders one page of a site's libraries. Every handle is checked before any text is built
    /// (<see cref="PanelRenderFailure.BadHandle"/>); more than <see cref="SitesPage.MaxEntries"/> libraries is
    /// <see cref="PanelRenderFailure.TooManyEntries"/>.
    /// </summary>
    public static RenderedPage Render(LibrariesView view)
    {
        ArgumentNullException.ThrowIfNull(view);
        string site = PanelHtml.Handle(view.Site);
        string? next = view.Next is null ? null : PanelHtml.Handle(view.Next);
        foreach (LibraryView library in view.Libraries)
        {
            ArgumentNullException.ThrowIfNull(library, nameof(view));
            PanelHtml.Handle(library.Handle);
        }

        if (view.Libraries.Count > SitesPage.MaxEntries)
        {
            throw new PanelRenderException(PanelRenderFailure.TooManyEntries);
        }

        StringBuilder b = new();
        b.Append("<p><a href=\"").Append(SharePointPaths.Sites).Append("\">")
            .Append(PanelHtml.Text(SharePointStrings.Get(SharePointText.AllSites))).Append("</a></p>\n");
        if (view.Libraries.Count == 0)
        {
            b.Append("<p>").Append(PanelHtml.Text(SharePointStrings.Get(SharePointText.NoLibraries))).Append("</p>\n");
        }
        else
        {
            b.Append("<ul class=\"entries\">\n");
            foreach (LibraryView library in view.Libraries)
            {
                b.Append("<li><a href=\"").Append(LibraryFolderPage.Address(site, PanelHtml.Handle(library.Handle), null, null))
                    .Append("\">").Append(PanelHtml.Text(PanelHtml.Shorten(library.Name))).Append("</a></li>\n");
            }

            b.Append("</ul>\n");
        }

        if (next is not null)
        {
            b.Append("<p><a href=\"").Append(SharePointPaths.Libraries).Append("?site=").Append(site).Append("&amp;page=")
                .Append(next).Append("\">").Append(PanelHtml.Text(PanelStrings.Get(PanelText.More))).Append("</a></p>\n");
        }

        SitesPage.AppendFooter(b);
        return PanelFrame.Render(PanelHtml.Text(PanelHtml.Shorten(view.Name)), b.ToString());
    }
}
