using System.Globalization;

namespace Datasec.Suite.Panel.Apps.Mailflow;

/// <summary>The keys of the texts only the Mailflow pages show.</summary>
internal enum MailflowText
{
    /// <summary>The inbox link.</summary>
    Inbox,

    /// <summary>The new-message link and title.</summary>
    NewMessage,

    /// <summary>An inbox with no message.</summary>
    NoMessages,

    /// <summary>In place of an empty subject.</summary>
    NoSubject,

    /// <summary>In place of an empty sender.</summary>
    NoSender,

    /// <summary>The mark of an unread message.</summary>
    Unread,

    /// <summary>The mark of a flagged message.</summary>
    Flagged,

    /// <summary>The mark of a message with attachments.</summary>
    Attachment,

    /// <summary>Before the sender.</summary>
    From,

    /// <summary>Before the To recipients and their field.</summary>
    To,

    /// <summary>Before the Cc recipients and their field.</summary>
    Cc,

    /// <summary>Before the subject field.</summary>
    Subject,

    /// <summary>Before the time a message arrived.</summary>
    Received,

    /// <summary>Before the message text field.</summary>
    Body,

    /// <summary>On a message page, in place of the body.</summary>
    BodyNotShown,

    /// <summary>After the recipients shown, with the count of the rest.</summary>
    AndMore,

    /// <summary>Under the new-message form.</summary>
    Separate,

    /// <summary>The send button.</summary>
    Send,

    /// <summary>A send that went.</summary>
    Sent,

    /// <summary>A send that was refused.</summary>
    NotSent,

    /// <summary>A send that may have gone.</summary>
    MayHaveBeenSent,
}

/// <summary>The texts of the Mailflow pages: plain ASCII, English only, each encoded by the page that shows it.</summary>
internal static class MailflowStrings
{
    /// <summary>The text of one key.</summary>
    internal static string Get(MailflowText key) => key switch
    {
        MailflowText.Inbox => "Inbox",
        MailflowText.NewMessage => "New message",
        MailflowText.NoMessages => "No messages.",
        MailflowText.NoSubject => "(no subject)",
        MailflowText.NoSender => "(unknown sender)",
        MailflowText.Unread => "Unread",
        MailflowText.Flagged => "Flagged",
        MailflowText.Attachment => "Attachment",
        MailflowText.From => "From:",
        MailflowText.To => "To:",
        MailflowText.Cc => "Cc:",
        MailflowText.Subject => "Subject:",
        MailflowText.Received => "Received:",
        MailflowText.Body => "Message:",
        MailflowText.BodyNotShown => "The message text is not shown on this printer.",
        MailflowText.AndMore => "and {0} more",
        MailflowText.Separate => "Separate addresses with commas.",
        MailflowText.Send => "Send",
        MailflowText.Sent => "Your message was sent.",
        MailflowText.NotSent => "Your message was not sent.",
        MailflowText.MayHaveBeenSent => "Your message may have been sent. Check your sent mail before you send it again.",
        _ => throw new ArgumentOutOfRangeException(nameof(key)),
    };

    /// <summary>When a message arrived, in universal time: <c>yyyy-MM-dd HH:mm UTC</c>.</summary>
    internal static string When(DateTimeOffset received) =>
        received.UtcDateTime.ToString("yyyy-MM-dd HH:mm", CultureInfo.InvariantCulture) + " UTC";

    /// <summary>The text after the recipients shown, with the count of the rest.</summary>
    internal static string AndMore(int rest) =>
        string.Format(CultureInfo.InvariantCulture, Get(MailflowText.AndMore), rest);
}
