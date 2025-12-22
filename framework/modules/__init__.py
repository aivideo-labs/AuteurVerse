from .fcb_stub import FCBStubModule
from .vbench_stub import VBenchStubModule

MODULE_REGISTRY = {
    VBenchStubModule.name: VBenchStubModule,
    FCBStubModule.name: FCBStubModule,
}
