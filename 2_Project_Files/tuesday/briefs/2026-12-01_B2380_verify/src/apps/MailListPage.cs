using System.Text;

namespace Datasec.Suite.Panel.Apps.Mailflow;

/// <summary>
/// The inbox, newest first: the new-message link, the messages (each links to its header page and shows its sender, when
/// it arrived and its marks), the More link of the next page's cursor, and the links to the launcher and to sign-out.
/// </summary>
public static class MailListPage
{
    /// <summary>The most messages one page shows (the Mailflow module's default page size).</summary>
    public const int MaxEntries = 25;

    /// <summary>
    /// Renders one page of the inbox. Every handle is checked before any text is built
    /// (<see cref="PanelRenderFailure.BadHandle"/>); more than <see cref="MaxEntries"/> messages is
    /// <see cref="PanelRenderFailure.TooManyEntries"/>.
    /// </summary>
    public static RenderedPage Render(MailListView view)
    {
        ArgumentNullException.ThrowIfNull(view);
        string? next = view.Next is null ? null : PanelHtml.Handle(view.Next);
        foreach (MailSummaryView message in view.Messages)
        {
            ArgumentNullException.ThrowIfNull(message, nameof(view));
            PanelHtml.Handle(message.Handle);
        }

        if (view.Messages.Count > MaxEntries)
        {
            throw new PanelRenderException(PanelRenderFailure.TooManyEntries);
        }

        StringBuilder b = new();
        b.Append("<p><a href=\"").Append(MailflowPaths.Compose).Append("\">")
            .Append(PanelHtml.Text(MailflowStrings.Get(MailflowText.NewMessage))).Append("</a></p>\n");
        if (view.Messages.Count == 0)
        {
            b.Append("<p>").Append(PanelHtml.Text(MailflowStrings.Get(MailflowText.NoMessages))).Append("</p>\n");
        }
        else
        {
            b.Append("<ul class=\"entries\">\n");
            foreach (MailSummaryView message in view.Messages)
            {
                b.Append("<li><a href=\"").Append(MailflowPaths.Message).Append("?message=").Append(PanelHtml.Handle(message.Handle))
                    .Append("\">").Append(Subject(message.Subject)).Append("</a> <span>").Append(Sender(message.From))
                    .Append("</span> <span>").Append(PanelHtml.Text(MailflowStrings.When(message.Received))).Append("</span>");
                AppendMarks(b, message.IsRead, message.IsFlagged, message.HasAttachments, " ");
                b.Append("</li>\n");
            }

            b.Append("</ul>\n");
        }

        if (next is not null)
        {
            b.Append("<p><a href=\"").Append(MailflowPaths.Inbox).Append("?page=").Append(next).Append("\">")
                .Append(PanelHtml.Text(PanelStrings.Get(PanelText.More))).Append("</a></p>\n");
        }

        AppendFooter(b);
        return PanelFrame.Render(PanelHtml.Text(PanelStrings.Get(PanelText.AppMailflow)), b.ToString());
    }

    /// <summary>A subject as shown: shortened and encoded, or the no-subject text.</summary>
    internal static string Subject(string subject) =>
        PanelHtml.Text(subject.Length == 0 ? MailflowStrings.Get(MailflowText.NoSubject) : PanelHtml.Shorten(subject));

    /// <summary>A sender as shown: shortened and encoded, or the unknown-sender text.</summary>
    internal static string Sender(string from) =>
        PanelHtml.Text(from.Length == 0 ? MailflowStrings.Get(MailflowText.NoSender) : PanelHtml.Shorten(from));

    /// <summary>The marks that hold, in the order unread, flagged, attachment, each a span after the separator.</summary>
    internal static void AppendMarks(StringBuilder b, bool isRead, bool isFlagged, bool hasAttachments, string separator)
    {
        if (!isRead)
        {
            b.Append(separator).Append("<span>").Append(PanelHtml.Text(MailflowStrings.Get(MailflowText.Unread))).Append("</span>");
        }

        if (isFlagged)
        {
            b.Append(separator).Append("<span>").Append(PanelHtml.Text(MailflowStrings.Get(MailflowText.Flagged))).Append("</span>");
        }

        if (hasAttachments)
        {
            b.Append(separator).Append("<span>").Append(PanelHtml.Text(MailflowStrings.Get(MailflowText.Attachment))).Append("</span>");
        }
    }

    /// <summary>The last line of every Mailflow page but the sent page: the launcher and sign-out links.</summary>
    internal static void AppendFooter(StringBuilder b)
    {
        b.Append("<p><a href=\"").Append(PanelPaths.Apps).Append("\">").Append(PanelHtml.Text(PanelStrings.Get(PanelText.Apps)))
            .Append("</a> <a href=\"").Append(PanelPaths.SignOut).Append("\">")
            .Append(PanelHtml.Text(PanelStrings.Get(PanelText.SignOut))).Append("</a></p>\n");
    }
}
