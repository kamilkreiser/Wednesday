using System.Text;

namespace Datasec.Suite.Panel.Apps.Mailflow;

/// <summary>
/// One message's header: the link back to the inbox, the sender, at most ten To and ten Cc recipients (then the count of
/// the rest), when it arrived, its marks, and the line that the message text is not shown. No body is rendered.
/// </summary>
public static class MailMessagePage
{
    /// <summary>The most recipients one line shows; the rest are counted.</summary>
    public const int MaxRecipientsShown = 10;

    /// <summary>Renders one message's header. The subject is the title.</summary>
    public static RenderedPage Render(MailHeaderView view)
    {
        ArgumentNullException.ThrowIfNull(view);
        StringBuilder b = new();
        b.Append("<p><a href=\"").Append(MailflowPaths.Inbox).Append("\">")
            .Append(PanelHtml.Text(MailflowStrings.Get(MailflowText.Inbox))).Append("</a></p>\n");
        b.Append("<p>").Append(PanelHtml.Text(MailflowStrings.Get(MailflowText.From))).Append(" <span>")
            .Append(MailListPage.Sender(view.From)).Append("</span></p>\n");
        AppendRecipients(b, MailflowText.To, view.To);
        AppendRecipients(b, MailflowText.Cc, view.Cc);
        b.Append("<p>").Append(PanelHtml.Text(MailflowStrings.Get(MailflowText.Received))).Append(" <span>")
            .Append(PanelHtml.Text(MailflowStrings.When(view.Received))).Append("</span></p>\n");
        if (!view.IsRead || view.IsFlagged || view.HasAttachments)
        {
            StringBuilder marks = new();
            MailListPage.AppendMarks(marks, view.IsRead, view.IsFlagged, view.HasAttachments, " ");
            b.Append("<p>").Append(marks.ToString(1, marks.Length - 1)).Append("</p>\n");
        }

        b.Append("<p>").Append(PanelHtml.Text(MailflowStrings.Get(MailflowText.BodyNotShown))).Append("</p>\n");
        MailListPage.AppendFooter(b);
        return PanelFrame.Render(MailListPage.Subject(view.Subject), b.ToString());
    }

    private static void AppendRecipients(StringBuilder b, MailflowText label, IReadOnlyList<string> recipients)
    {
        if (recipients.Count == 0)
        {
            return;
        }

        b.Append("<p>").Append(PanelHtml.Text(MailflowStrings.Get(label)));
        for (int i = 0; i < recipients.Count && i < MaxRecipientsShown; i++)
        {
            ArgumentNullException.ThrowIfNull(recipients[i], nameof(recipients));
            b.Append(" <span>").Append(PanelHtml.Text(PanelHtml.Shorten(recipients[i]))).Append("</span>");
        }

        if (recipients.Count > MaxRecipientsShown)
        {
            b.Append(" <span>").Append(PanelHtml.Text(MailflowStrings.AndMore(recipients.Count - MaxRecipientsShown))).Append("</span>");
        }

        b.Append("</p>\n");
    }
}
