using Datasec.Suite.Panel.Apps.SharePoint;
using Xunit;

namespace Datasec.Suite.Panel.SharePoint.Tests;

/// <summary>Each place a SharePoint page shows a name cuts a long one to 77 characters and three dots.</summary>
public class SharePointNameCutTests
{
    /// <summary>The site list: a long site name is cut in its link.</summary>
    [Fact]
    public void SN01_a_long_site_name_is_cut_on_the_site_list()
    {
        string html = SitesPage.Render(new SitesView(null, [new SiteView("S1", new string('s', 200))], null)).Html;
        Assert.Contains("<li><a href=\"/panel/sharepoint/libraries?site=S1\">" + new string('s', 77) + "...</a></li>\n", html, StringComparison.Ordinal);
        Assert.DoesNotContain(new string('s', 78), html, StringComparison.Ordinal);
    }

    /// <summary>A site's libraries: a long library name is cut in its link, and a long site name is cut in the title.</summary>
    [Fact]
    public void SN02_a_long_library_name_and_a_long_title_are_cut_on_the_libraries_page()
    {
        string html = LibrariesPage.Render(new LibrariesView("S1", new string('n', 200), [new LibraryView("L1", new string('l', 200))], null)).Html;
        Assert.Contains("<li><a href=\"/panel/sharepoint/folder?site=S1&amp;library=L1\">" + new string('l', 77) + "...</a></li>\n", html, StringComparison.Ordinal);
        Assert.Contains("<title>" + new string('n', 77) + "...</title>", html, StringComparison.Ordinal);
        Assert.Contains("<h1>" + new string('n', 77) + "...</h1>", html, StringComparison.Ordinal);
        Assert.DoesNotContain(new string('l', 78), html, StringComparison.Ordinal);
        Assert.DoesNotContain(new string('n', 78), html, StringComparison.Ordinal);
    }

    /// <summary>A library folder: a long item name is cut for each kind, and a long folder name is cut in the title.</summary>
    [Fact]
    public void SN03_a_long_item_name_and_a_long_title_are_cut_on_the_folder_page()
    {
        LibraryItemView[] items =
        [
            new("E1", new string('d', 200), SharePointItemKind.Folder),
            new("E2", new string('f', 200), SharePointItemKind.File),
            new("E3", new string('o', 200), SharePointItemKind.Other),
        ];
        string html = LibraryFolderPage.Render(new LibraryFolderView("S1", "L1", null, new string('n', 200), items, null, null)).Html;
        Assert.Contains("<li><a href=\"/panel/sharepoint/folder?site=S1&amp;library=L1&amp;folder=E1\">" + new string('d', 77) + "...</a> <span>Folder</span></li>\n", html, StringComparison.Ordinal);
        Assert.Contains("<li><span>" + new string('f', 77) + "...</span> <span>File</span></li>\n", html, StringComparison.Ordinal);
        Assert.Contains("<li><span>" + new string('o', 77) + "...</span></li>\n", html, StringComparison.Ordinal);
        Assert.Contains("<title>" + new string('n', 77) + "...</title>", html, StringComparison.Ordinal);
        Assert.Contains("<h1>" + new string('n', 77) + "...</h1>", html, StringComparison.Ordinal);
        foreach (char c in "dfon")
        {
            Assert.DoesNotContain(new string(c, 78), html, StringComparison.Ordinal);
        }
    }

    /// <summary>The scan page: a long folder name is cut where the scan goes, and a long column name is cut in its label.</summary>
    [Fact]
    public void SN04_a_long_folder_name_and_a_long_column_name_are_cut_on_the_scan_page()
    {
        ColumnField[] columns = [new("C1", new string('c', 200), SharePointColumnKind.Text)];
        string html = LibraryScanPage.Render(new LibraryScanView("S1", "L1", null, new string('n', 200), columns), "K1").Html;
        Assert.Contains("<p>The scan will be saved in: <span>" + new string('n', 77) + "...</span></p>\n", html, StringComparison.Ordinal);
        Assert.Contains("<p><span>" + new string('c', 77) + "...</span> <input type=\"text\" name=\"col-C1\" value=\"\"></p>\n", html, StringComparison.Ordinal);
        Assert.DoesNotContain(new string('c', 78), html, StringComparison.Ordinal);
        Assert.DoesNotContain(new string('n', 78), html, StringComparison.Ordinal);
    }
}
