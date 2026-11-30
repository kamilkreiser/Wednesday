using System.Globalization;
using System.Text;

namespace Datasec.Suite.Panel;

/// <summary>
/// One rendered page: its markup, the Content-Security-Policy value the host sends with it, and its size in bytes.
/// <see cref="ToString"/> holds the byte count only.
/// </summary>
public sealed class RenderedPage
{
    internal RenderedPage(string html, string contentSecurityPolicy)
    {
        Html = html;
        ContentSecurityPolicy = contentSecurityPolicy;
        ByteCount = Encoding.UTF8.GetByteCount(html);
    }

    /// <summary>The page's markup: printable ASCII and line feeds.</summary>
    public string Html { get; }

    /// <summary>The Content-Security-Policy value for the page's response header.</summary>
    public string ContentSecurityPolicy { get; }

    /// <summary>The UTF-8 byte count of <see cref="Html"/>.</summary>
    public int ByteCount { get; }

    /// <summary>The byte count only.</summary>
    public override string ToString() => ByteCount.ToString(CultureInfo.InvariantCulture);
}

/// <summary>The one frame every page is written in: the head, the stylesheet link, the heading and the script tag.</summary>
internal static class PanelFrame
{
    /// <summary>The most bytes one page may weigh at its worst case.</summary>
    internal const int PageBudget = 65536;

    /// <summary>The Content-Security-Policy value of every page: nothing but the server's own stylesheet, script, images and forms.</summary>
    internal const string ContentSecurityPolicy = "default-src 'none'; style-src 'self'; script-src 'self'; img-src 'self'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'";

    /// <summary>Writes the frame around a body. The title is already encoded; the body is markup the page wrote.</summary>
    internal static RenderedPage Render(string encodedTitle, string body)
    {
        ArgumentNullException.ThrowIfNull(encodedTitle);
        ArgumentNullException.ThrowIfNull(body);
        StringBuilder b = new();
        b.Append("<!DOCTYPE html>\n");
        b.Append("<html lang=\"en\">\n");
        b.Append("<head>\n");
        b.Append("<meta charset=\"utf-8\">\n");
        b.Append("<meta name=\"viewport\" content=\"width=device-width\">\n");
        b.Append("<title>").Append(encodedTitle).Append("</title>\n");
        b.Append("<link rel=\"stylesheet\" href=\"").Append(PanelPaths.Stylesheet).Append("\">\n");
        b.Append("</head>\n");
        b.Append("<body>\n");
        b.Append("<h1>").Append(encodedTitle).Append("</h1>\n");
        b.Append(body);
        b.Append("<script src=\"").Append(PanelPaths.Script).Append("\"></script>\n");
        b.Append("</body>\n");
        b.Append("</html>\n");
        return new RenderedPage(b.ToString(), ContentSecurityPolicy);
    }
}
