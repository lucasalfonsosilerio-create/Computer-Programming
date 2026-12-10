import holiday_tools

greetLu = holiday_tools.greet("Lucas")
greetPu = holiday_tools.greet("Emilia")
greetGu = holiday_tools.greet("Julien")
print(greetLu, greetPu, greetGu)

from holiday_tools import ELF_EXCUSES
from holiday_tools import elf_excuse

print(elf_excuse())
print(elf_excuse())
print(elf_excuse())

print(holiday_tools.MAX_COCOA)

from holiday_tools import ugly_sweater

print(ugly_sweater())
print(ugly_sweater())
print(ugly_sweater())

import holiday_tools as ht
print(ht.reindeer_name("Lucas"))

from holiday_tools import naughty_or_nice
print(naughty_or_nice("Lucas"))