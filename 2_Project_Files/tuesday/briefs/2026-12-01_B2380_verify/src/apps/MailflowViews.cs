namespace Datasec.Suite.Panel.Apps.Mailflow;

/// <summary>How a send ended, as the sent page tells it.</summary>
public enum MailSendOutcome
{
    /// <summary>The message was sent.</summary>
    Sent,

    /// <summary>The send was refused: the message was not sent.</summary>
    NotSent,

    /// <summary>The send may have gone: the user is told to look before sending again.</summary>
    MayHaveBeenSent,
}

/// <summary>
/// One message of a folder page: the host's handle, the sender as shown (a name or an address, the host's choice; empty
/// when there is none), the subject (empty when there is none), when it arrived and its three marks. <see cref="ToString"/>
/// holds no value.
/// </summary>
public sealed class MailSummaryView
{
    /// <summary>One message. The handle is checked when a page renders it.</summary>
    public MailSummaryView(string handle, string from, string subject, DateTimeOffset received, bool isRead, bool hasAttachments, bool isFlagged)
    {
        ArgumentNullException.ThrowIfNull(from);
        ArgumentNullException.ThrowIfNull(subject);
        Handle = handle;
        From = from;
        Subject = subject;
        Received = received;
        IsRead = isRead;
        HasAttachments = hasAttachments;
        IsFlagged = isFlagged;
    }

    /// <summary>The host's handle for the message (never a message id).</summary>
    public string Handle { get; }

    /// <summary>The sender as shown.</summary>
    public string From { get; }

    /// <summary>The subject.</summary>
    public string Subject { get; }

    /// <summary>When the message arrived.</summary>
    public DateTimeOffset Received { get; }

    /// <summary>True when the message is read.</summary>
    public bool IsRead { get; }

    /// <summary>True when the message has attachments.</summary>
    public bool HasAttachments { get; }

    /// <summary>True when the message is flagged.</summary>
    public bool IsFlagged { get; }

    /// <summary>No value.</summary>
    public override string ToString() => "message";
}

/// <summary>One page of the inbox, newest first, and the next page's cursor (null when there is none).</summary>
public sealed class MailListView
{
    /// <summary>One page of messages. The handles are checked when the page renders them.</summary>
    public MailListView(IReadOnlyList<MailSummaryView> messages, string? next)
    {
        ArgumentNullException.ThrowIfNull(messages);
        Messages = messages;
        Next = next;
    }

    internal IReadOnlyList<MailSummaryView> Messages { get; }

    internal string? Next { get; }
}

/// <summary>
/// One message's header: the sender as shown, the To and Cc recipients as shown, the subject, when it arrived and its
/// three marks. The body is not part of it.
/// </summary>
public sealed class MailHeaderView
{
    /// <summary>One header.</summary>
    public MailHeaderView(string from, IReadOnlyList<string> to, IReadOnlyList<string> cc, string subject, DateTimeOffset received, bool isRead, bool hasAttachments, bool isFlagged)
    {
        ArgumentNullException.ThrowIfNull(from);
        ArgumentNullException.ThrowIfNull(to);
        ArgumentNullException.ThrowIfNull(cc);
        ArgumentNullException.ThrowIfNull(subject);
        From = from;
        To = to;
        Cc = cc;
        Subject = subject;
        Received = received;
        IsRead = isRead;
        HasAttachments = hasAttachments;
        IsFlagged = isFlagged;
    }

    internal string From { get; }

    internal IReadOnlyList<string> To { get; }

    internal IReadOnlyList<string> Cc { get; }

    internal string Subject { get; }

    internal DateTimeOffset Received { get; }

    internal bool IsRead { get; }

    internal bool HasAttachments { get; }

    internal bool IsFlagged { get; }
}
