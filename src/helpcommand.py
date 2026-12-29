import commandparser


class HelpCommandParser(commandparser.CommandParser):
    def get_command(self, args):
        if len(args) > 1 and args[1].lower() in ('-h', '--help'):
            return HelpCommand()
        return super().get_command(args)

    def fill_command(self, args):
        return HelpCommand()


class HelpCommand(commandparser.Command):
    @property
    def expects_input(self):
        return False

    def begin(self):
        pass

    def end(self):
        return """Usage: python3 ptxttools <command> [command args] [common options]

Commands (case insensitive, partial names accepted):
  align <separator>          Align input lines on a separator.
  countlines                 Echo lines and report the line count.
  formattimesheet            Format timesheet entries.
  htmltomarkdown             Convert basic HTML tags to Markdown.
  prefixlines <text>         Add text to the start of each line.
  sort                       Sort lines by length.
  tabulate <delimiter> [complete-lines]
                             Align delimited columns.
  version                    Show the version.
  help, -h, --help           Show this help without reading input.

Common options:
  -i, --input <path>         Read from a file (default: standard input).
  -o, --output <path>        Write to a file (default: standard output)."""
