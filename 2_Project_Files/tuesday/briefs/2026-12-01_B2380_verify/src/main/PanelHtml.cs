using System.Globalization;
using System.Text;

namespace Datasec.Suite.Panel;

/// <summary>
/// The three rules every value meets before it reaches a page: <see cref="Text"/> encodes a value to printable ASCII,
/// <see cref="Shorten"/> cuts a long display name, <see cref="Handle"/> takes only a narrow handle (README.md).
/// </summary>
internal static class PanelHtml
{
    /// <summary>A display name over this many UTF-16 units is cut by <see cref="Shorten"/>.</summary>
    internal const int DisplayLimit = 80;

    /// <summary>The most characters a handle, a cursor, a form key or a reference may hold.</summary>
    internal const int HandleLimit = 128;

    private const string Replacement = "&#65533;";
    private const string Ellipsis = "...";
    private const int FirstControl = 0x7F;
    private const int LastControl = 0x9F;

    /// <summary>
    /// Encodes a value, one UTF-16 unit at a time: a surrogate pair is one decimal reference, any other surrogate and every
    /// control character (U+0000 to U+001F, U+007F to U+009F) is the replacement reference, the five markup characters are
    /// entities, any other unit above U+007E is a decimal reference. The text is printable ASCII and is safe in element
    /// content and inside a double-quoted attribute.
    /// </summary>
    internal static string Text(string value)
    {
        ArgumentNullException.ThrowIfNull(value);
        StringBuilder b = new(value.Length);
        for (int i = 0; i < value.Length; i++)
        {
            char c = value[i];
            if (char.IsHighSurrogate(c) && i + 1 < value.Length && char.IsLowSurrogate(value[i + 1]))
            {
                b.Append("&#").Append(char.ConvertToUtf32(c, value[i + 1]).ToString(CultureInfo.InvariantCulture)).Append(';');
                i++;
            }
            else if (char.IsSurrogate(c))
            {
                b.Append(Replacement); // a lone surrogate half
            }
            else if (c < ' ' || (c >= FirstControl && c <= LastControl))
            {
                b.Append(Replacement); // a control character
            }
            else if (c > '~')
            {
                b.Append("&#").Append(((int)c).ToString(CultureInfo.InvariantCulture)).Append(';');
            }
            else
            {
                switch (c)
                {
                    case '&': b.Append("&amp;"); break;
                    case '<': b.Append("&lt;"); break;
                    case '>': b.Append("&gt;"); break;
                    case '"': b.Append("&quot;"); break;
                    case '\'': b.Append("&#39;"); break;
                    default: b.Append(c); break;
                }
            }
        }

        return b.ToString();
    }

    /// <summary>
    /// A display name over <see cref="DisplayLimit"/> units becomes its first 77 units and three dots; when unit 77 is the
    /// high half of a pair, its first 76 and three dots, so no pair is split. A name within the limit is returned as it is.
    /// </summary>
    internal static string Shorten(string value)
    {
        ArgumentNullException.ThrowIfNull(value);
        if (value.Length <= DisplayLimit)
        {
            return value;
        }

        int keep = DisplayLimit - Ellipsis.Length;
        if (char.IsHighSurrogate(value[keep - 1]))
        {
            keep--;
        }

        return value[..keep] + Ellipsis;
    }

    /// <summary>
    /// Returns the value when it is a handle: 1 to <see cref="HandleLimit"/> characters, each a letter A to Z or a to z, a
    /// digit, an underscore or a hyphen. Anything else, null among it, is <see cref="PanelRenderFailure.BadHandle"/>.
    /// Such a value needs no escaping in an address or in markup.
    /// </summary>
    internal static string Handle(string? value)
    {
        if (!IsHandle(value))
        {
            throw new PanelRenderException(PanelRenderFailure.BadHandle);
        }

        return value!;
    }

    /// <summary>True when the value meets the handle rule of <see cref="Handle"/>; tested one character at a time.</summary>
    internal static bool IsHandle(string? value)
    {
        if (value is null || value.Length < 1 || value.Length > HandleLimit)
        {
            return false;
        }

        foreach (char c in value)
        {
            bool ok = (c >= 'A' && c <= 'Z') || (c >= 'a' && c <= 'z') || (c >= '0' && c <= '9') || c == '_' || c == '-';
            if (!ok)
            {
                return false;
            }
        }

        return true;
    }
}
