# emacs: -*- mode: python; py-indent-offset: 4; indent-tabs-mode: nil -*-
# vi: set ft=python sts=4 ts=4 sw=4 et:
#
# Copyright The NiPreps Developers <nipreps@gmail.com>
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
# We support and encourage derived works from this project, please read
# about our expectations at
#
#     https://www.nipreps.org/community/licensing/
#
"""Test the write_reportlet node (``DerivativesDataSink``)."""

from pathlib import Path

import pytest

from mriqc_flyte._helpers import new_workdir
from mriqc_flyte.shared import reportlet_impl
from mriqc_flyte.testing import baseline_node


@pytest.mark.baseline
def test_derivative_data_sink_zoomed(tmp_path):
    baseline_zoomed = baseline_node("run-1", "anat_report_wf", "PlotMosaicZoomed")

    # in_file = conformed
    # bxbox_mask_file = synthstrip's brain_mask

    baseline_file = baseline_zoomed["outputs"]["out_file"]
    cwd = new_workdir(tmp_path, "reportlets")
    out = reportlet_impl(
        in_file=baseline_file,
        bids_relpath="sub-50137/anat/sub-50137_T1w.nii.gz",
        desc="zoomed",
        cwd=cwd,
    )

    baseline_reportlet = baseline_node("run-1", "anat_report_wf", "ds_report_zoomed")
    expected_out = baseline_reportlet["outputs"]["_traits_cache_out_file"][0]

    # assert out relpath is in expected one
    assert out in expected_out
    # assert copy is byte-identical
    assert (Path(cwd) / "reportlets" / out).read_bytes() == Path(expected_out).read_bytes()
