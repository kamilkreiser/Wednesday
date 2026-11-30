using System.Text;

namespace Datasec.Suite.Panel.Apps.SharePoint;

/// <summary>
/// The scan page of a library folder: where the scan goes, one POST form with the handles, the form key and one field per
/// column offered, and a Cancel link back to the folder.
/// </summary>
public static class LibraryScanPage
{
    /// <summary>The most columns the scan page offers.</summary>
    public const int MaxColumns = 10;

    /// <summary>
    /// Renders the scan page. The handles, every column's field handle and the form key are checked before any text is
    /// built (<see cref="PanelRenderFailure.BadHandle"/>); more than <see cref="MaxColumns"/> columns is
    /// <see cref="PanelRenderFailure.TooManyEntries"/>.
    /// </summary>
    public static RenderedPage Render(LibraryScanView view, string key)
    {
        ArgumentNullException.ThrowIfNull(view);
        string site = PanelHtml.Handle(view.Site);
        string library = PanelHtml.Handle(view.Library);
        string? folder = view.Folder is null ? null : PanelHtml.Handle(view.Folder);
        string k = PanelHtml.Handle(key);
        foreach (ColumnField column in view.Columns)
        {
            ArgumentNullException.ThrowIfNull(column, nameof(view));
            PanelHtml.Handle(column.Field);
        }

        if (view.Columns.Count > MaxColumns)
        {
            throw new PanelRenderException(PanelRenderFailure.TooManyEntries);
        }

        StringBuilder b = new();
        b.Append("<p>").Append(PanelHtml.Text(PanelStrings.Get(PanelText.ScanSavedIn))).Append(" <span>")
            .Append(PanelHtml.Text(PanelHtml.Shorten(view.Name))).Append("</span></p>\n");
        b.Append("<form method=\"post\" action=\"").Append(SharePointPaths.Scan).Append("\">\n");
        b.Append("<input type=\"hidden\" name=\"site\" value=\"").Append(site).Append("\">\n");
        b.Append("<input type=\"hidden\" name=\"library\" value=\"").Append(library).Append("\">\n");
        if (folder is not null)
        {
            b.Append("<input type=\"hidden\" name=\"folder\" value=\"").Append(folder).Append("\">\n");
        }

        b.Append("<input type=\"hidden\" name=\"key\" value=\"").Append(k).Append("\">\n");
        if (view.Columns.Count > 0)
        {
            b.Append("<p>").Append(PanelHtml.Text(SharePointStrings.Get(SharePointText.ScanDetails))).Append("</p>\n");
            foreach (ColumnField column in view.Columns)
            {
                string name = SharePointPaths.ColumnFieldPrefix + PanelHtml.Handle(column.Field);
                string label = PanelHtml.Text(PanelHtml.Shorten(column.Name));
                if (column.Kind == SharePointColumnKind.Boolean)
                {
                    b.Append("<p><input type=\"checkbox\" name=\"").Append(name).Append("\" value=\"yes\"> <span>").Append(label)
                        .Append("</span></p>\n");
                }
                else if (column.Kind == SharePointColumnKind.DateTime)
                {
                    b.Append("<p><span>").Append(label).Append("</span> <span>")
                        .Append(PanelHtml.Text(SharePointStrings.Get(SharePointText.DateHint))).Append("</span> <input type=\"text\" name=\"")
                        .Append(name).Append("\" value=\"\"></p>\n");
                }
                else
                {
                    b.Append("<p><span>").Append(label).Append("</span> <input type=\"text\" name=\"").Append(name)
                        .Append("\" value=\"\"></p>\n");
                }
            }
        }

        b.Append("<button type=\"submit\">").Append(PanelHtml.Text(PanelStrings.Get(PanelText.ScanStart))).Append("</button>\n");
        b.Append("</form>\n");
        b.Append("<p><a href=\"").Append(LibraryFolderPage.Address(site, library, folder, null)).Append("\">")
            .Append(PanelHtml.Text(PanelStrings.Get(PanelText.Cancel))).Append("</a></p>\n");
        return PanelFrame.Render(PanelHtml.Text(SharePointStrings.Get(SharePointText.ScanTitle)), b.ToString());
    }
}
