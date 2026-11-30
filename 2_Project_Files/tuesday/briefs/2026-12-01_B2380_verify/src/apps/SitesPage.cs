using System.Text;

namespace Datasec.Suite.Panel.Apps.SharePoint;

/// <summary>
/// The SharePoint site list: one GET search form showing the typed text again, the sites (each links to its libraries),
/// the More link of the next page's cursor, and the links to the launcher and to sign-out.
/// </summary>
public static class SitesPage
{
    /// <summary>The most entries one SharePoint page shows; the host pages through the rest with the cursor.</summary>
    public const int MaxEntries = 25;

    /// <summary>The longest typed text shown again in the search box (the SharePoint module's query bound).</summary>
    public const int MaxQueryLength = 255;

    /// <summary>
    /// Renders one page of sites. Every handle is checked before any text is built
    /// (<see cref="PanelRenderFailure.BadHandle"/>); more than <see cref="MaxEntries"/> sites is
    /// <see cref="PanelRenderFailure.TooManyEntries"/>. A typed text over <see cref="MaxQueryLength"/> is not shown again.
    /// </summary>
    public static RenderedPage Render(SitesView view)
    {
        ArgumentNullException.ThrowIfNull(view);
        string? next = view.Next is null ? null : PanelHtml.Handle(view.Next);
        foreach (SiteView site in view.Sites)
        {
            ArgumentNullException.ThrowIfNull(site, nameof(view));
            PanelHtml.Handle(site.Handle);
        }

        if (view.Sites.Count > MaxEntries)
        {
            throw new PanelRenderException(PanelRenderFailure.TooManyEntries);
        }

        string query = view.Query is null || view.Query.Length > MaxQueryLength ? string.Empty : PanelHtml.Text(view.Query);
        StringBuilder b = new();
        b.Append("<form method=\"get\" action=\"").Append(SharePointPaths.Sites).Append("\">\n");
        b.Append("<p>").Append(PanelHtml.Text(SharePointStrings.Get(SharePointText.FindSite)))
            .Append(" <input type=\"text\" name=\"q\" value=\"").Append(query).Append("\"> <button type=\"submit\">")
            .Append(PanelHtml.Text(SharePointStrings.Get(SharePointText.Search))).Append("</button></p>\n");
        b.Append("</form>\n");
        if (view.Sites.Count == 0)
        {
            b.Append("<p>").Append(PanelHtml.Text(SharePointStrings.Get(SharePointText.NoSites))).Append("</p>\n");
        }
        else
        {
            b.Append("<ul class=\"entries\">\n");
            foreach (SiteView site in view.Sites)
            {
                b.Append("<li><a href=\"").Append(SharePointPaths.Libraries).Append("?site=").Append(PanelHtml.Handle(site.Handle))
                    .Append("\">").Append(PanelHtml.Text(PanelHtml.Shorten(site.Name))).Append("</a></li>\n");
            }

            b.Append("</ul>\n");
        }

        if (next is not null)
        {
            b.Append("<p><a href=\"").Append(SharePointPaths.Sites).Append("?page=").Append(next).Append("\">")
                .Append(PanelHtml.Text(PanelStrings.Get(PanelText.More))).Append("</a></p>\n");
        }

        AppendFooter(b);
        return PanelFrame.Render(PanelHtml.Text(PanelStrings.Get(PanelText.AppSharePoint)), b.ToString());
    }

    /// <summary>The last line of every SharePoint list page: the launcher and sign-out links.</summary>
    internal static void AppendFooter(StringBuilder b)
    {
        b.Append("<p><a href=\"").Append(PanelPaths.Apps).Append("\">").Append(PanelHtml.Text(PanelStrings.Get(PanelText.Apps)))
            .Append("</a> <a href=\"").Append(PanelPaths.SignOut).Append("\">")
            .Append(PanelHtml.Text(PanelStrings.Get(PanelText.SignOut))).Append("</a></p>\n");
    }
}
