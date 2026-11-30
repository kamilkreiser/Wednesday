using System.Text;

namespace Datasec.Suite.Panel.Apps.Mailflow;

/// <summary>
/// The new-message form and the page after its send. The form is one POST form with four empty text fields (To, Cc,
/// Subject, Message) and the form key; no field is filled in by the page.
/// </summary>
public static class MailComposePage
{
    /// <summary>Renders the new-message form. The form key is checked before any text is built (<see cref="PanelRenderFailure.BadHandle"/>).</summary>
    public static RenderedPage Render(string key)
    {
        string k = PanelHtml.Handle(key);
        StringBuilder b = new();
        b.Append("<form method=\"post\" action=\"").Append(MailflowPaths.Compose).Append("\">\n");
        AppendField(b, MailflowText.To, "to");
        AppendField(b, MailflowText.Cc, "cc");
        AppendField(b, MailflowText.Subject, "subject");
        AppendField(b, MailflowText.Body, "body");
        b.Append("<input type=\"hidden\" name=\"key\" value=\"").Append(k).Append("\">\n");
        b.Append("<button type=\"submit\">").Append(PanelHtml.Text(MailflowStrings.Get(MailflowText.Send))).Append("</button>\n");
        b.Append("</form>\n");
        b.Append("<p>").Append(PanelHtml.Text(MailflowStrings.Get(MailflowText.Separate))).Append("</p>\n");
        b.Append("<p><a href=\"").Append(MailflowPaths.Inbox).Append("\">")
            .Append(PanelHtml.Text(PanelStrings.Get(PanelText.Cancel))).Append("</a></p>\n");
        return PanelFrame.Render(PanelHtml.Text(MailflowStrings.Get(MailflowText.NewMessage)), b.ToString());
    }

    /// <summary>
    /// Renders the page after a send: its outcome's text and the link to the inbox. Any value but
    /// <see cref="MailSendOutcome.Sent"/> and <see cref="MailSendOutcome.NotSent"/> is told as one that may have been sent.
    /// </summary>
    public static RenderedPage RenderOutcome(MailSendOutcome outcome)
    {
        MailflowText text = outcome switch
        {
            MailSendOutcome.Sent => MailflowText.Sent,
            MailSendOutcome.NotSent => MailflowText.NotSent,
            _ => MailflowText.MayHaveBeenSent,
        };
        StringBuilder b = new();
        b.Append("<p>").Append(PanelHtml.Text(MailflowStrings.Get(text))).Append("</p>\n");
        b.Append("<p><a href=\"").Append(MailflowPaths.Inbox).Append("\">")
            .Append(PanelHtml.Text(MailflowStrings.Get(MailflowText.Inbox))).Append("</a></p>\n");
        return PanelFrame.Render(PanelHtml.Text(MailflowStrings.Get(MailflowText.NewMessage)), b.ToString());
    }

    private static void AppendField(StringBuilder b, MailflowText label, string name)
    {
        b.Append("<p><span>").Append(PanelHtml.Text(MailflowStrings.Get(label))).Append("</span> <input type=\"text\" name=\"")
            .Append(name).Append("\" value=\"\"></p>\n");
    }
}
