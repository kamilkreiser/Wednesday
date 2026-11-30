namespace Datasec.Suite.Panel.Apps.Teams;

/// <summary>One team the user has joined: the host's handle and its name. <see cref="ToString"/> holds no value.</summary>
public sealed class TeamView
{
    /// <summary>One team. The handle is checked when a page renders it.</summary>
    public TeamView(string handle, string name)
    {
        ArgumentNullException.ThrowIfNull(name);
        Handle = handle;
        Name = name;
    }

    /// <summary>The host's handle for the team (never a team id).</summary>
    public string Handle { get; }

    /// <summary>The team's name as the user sees it.</summary>
    public string Name { get; }

    /// <summary>No value.</summary>
    public override string ToString() => "team";
}

/// <summary>One page of the joined teams and the next page's cursor (null when there is none).</summary>
public sealed class TeamsView
{
    /// <summary>One page of teams. The handles are checked when the page renders them.</summary>
    public TeamsView(IReadOnlyList<TeamView> teams, string? next)
    {
        ArgumentNullException.ThrowIfNull(teams);
        Teams = teams;
        Next = next;
    }

    internal IReadOnlyList<TeamView> Teams { get; }

    internal string? Next { get; }
}

/// <summary>One channel of a team: the host's handle and its name. <see cref="ToString"/> holds no value.</summary>
public sealed class ChannelView
{
    /// <summary>One channel. The handle is checked when a page renders it.</summary>
    public ChannelView(string handle, string name)
    {
        ArgumentNullException.ThrowIfNull(name);
        Handle = handle;
        Name = name;
    }

    /// <summary>The host's handle for the channel (never a channel id).</summary>
    public string Handle { get; }

    /// <summary>The channel's name as the user sees it.</summary>
    public string Name { get; }

    /// <summary>No value.</summary>
    public override string ToString() => "channel";
}

/// <summary>One page of a team's channels: the team's handle and name, the channels and the next page's cursor.</summary>
public sealed class ChannelsView
{
    /// <summary>One page of channels. The handles are checked when the page renders them.</summary>
    public ChannelsView(string team, string name, IReadOnlyList<ChannelView> channels, string? next)
    {
        ArgumentNullException.ThrowIfNull(name);
        ArgumentNullException.ThrowIfNull(channels);
        Team = team;
        Name = name;
        Channels = channels;
        Next = next;
    }

    internal string Team { get; }

    internal string Name { get; }

    internal IReadOnlyList<ChannelView> Channels { get; }

    internal string? Next { get; }
}

/// <summary>The scan page of a channel: the team's and the channel's handles and names.</summary>
public sealed class ChannelScanView
{
    /// <summary>One scan page. The handles are checked when the page renders them.</summary>
    public ChannelScanView(string team, string channel, string teamName, string channelName)
    {
        ArgumentNullException.ThrowIfNull(teamName);
        ArgumentNullException.ThrowIfNull(channelName);
        Team = team;
        Channel = channel;
        TeamName = teamName;
        ChannelName = channelName;
    }

    internal string Team { get; }

    internal string Channel { get; }

    internal string TeamName { get; }

    internal string ChannelName { get; }
}
