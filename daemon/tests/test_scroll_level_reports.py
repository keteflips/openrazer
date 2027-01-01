# SPDX-License-Identifier: GPL-2.0-or-later

import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


BUILDERS = (
    'razer_chroma_misc_set_scroll_acceleration_level',
    'razer_chroma_misc_get_scroll_acceleration_level',
    'razer_chroma_misc_set_scroll_smart_reel_level',
    'razer_chroma_misc_get_scroll_smart_reel_level',
)


class ScrollLevelReportTest(unittest.TestCase):
    def test_report_builders_use_the_expected_protocol_bytes(self):
        compiler = shutil.which('cc')
        if compiler is None:
            self.skipTest('A C compiler is required for the isolated report test')
        source = (Path(__file__).resolve().parents[2] / 'driver/razerchromacommon.c').read_text()
        builders = []
        for name in BUILDERS:
            match = re.search(
                r'struct razer_report ' + name + r'\([^)]*\)\n\{.*?\n\}',
                source,
                re.DOTALL,
            )
            self.assertIsNotNone(match, name)
            builders.append(match.group(0))
        harness = '''
#include <assert.h>
#include <stddef.h>
#define VARSTORE 1
struct razer_report {
    unsigned char command_class;
    struct { unsigned char id; } command_id;
    unsigned char data_size;
    unsigned char arguments[80];
};
static unsigned char expected_class;
static unsigned char expected_id;
static unsigned char expected_size;
static struct razer_report get_razer_report(unsigned char command_class,
                                            unsigned char command_id,
                                            unsigned char data_size)
{
    assert(command_class == expected_class);
    assert(command_id == expected_id);
    assert(data_size == expected_size);
    struct razer_report report = {0};
    report.command_class = command_class;
    report.command_id.id = command_id;
    report.data_size = data_size;
    return report;
}
''' + '\n'.join(builders) + '''
int main(void)
{
    expected_class = 0x02;
    expected_size = 0x02;

    expected_id = 0x22;
    struct razer_report report = razer_chroma_misc_set_scroll_acceleration_level(3);
    assert(report.arguments[0] == VARSTORE && report.arguments[1] == 3);
    expected_id = 0xA2;
    report = razer_chroma_misc_get_scroll_acceleration_level();
    assert(report.arguments[0] == VARSTORE);

    expected_id = 0x23;
    report = razer_chroma_misc_set_scroll_smart_reel_level(4);
    assert(report.arguments[0] == VARSTORE && report.arguments[1] == 4);
    expected_id = 0xA3;
    report = razer_chroma_misc_get_scroll_smart_reel_level();
    assert(report.arguments[0] == VARSTORE);
    return 0;
}
'''
        with tempfile.TemporaryDirectory(prefix='openrazer-scroll-level-') as directory:
            binary = str(Path(directory) / 'test-scroll-level')
            compiled = subprocess.run(
                [compiler, '-std=c11', '-Wall', '-Wextra', '-Werror', '-Wno-unused-parameter',
                 '-x', 'c', '-', '-o', binary],
                input=harness, capture_output=True, text=True)
            self.assertEqual(compiled.returncode, 0, compiled.stderr)
            result = subprocess.run([binary], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == '__main__':
    unittest.main()
