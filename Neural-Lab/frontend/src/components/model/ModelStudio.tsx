import { useCallback, useMemo, useRef, useState } from 'react'

import {

  ReactFlow, ReactFlowProvider, Background, Controls, MiniMap,

  Handle, Position, addEdge, useNodesState, useEdgesState,

  useReactFlow, type Node, type Edge, type NodeProps, type Connection

} from '@xyflow/react'

import '@xyflow/react/dist/style.css'

import {

  Network, Layers, Zap, GitBranch, Plus, Search, Save, FolderOpen, FolderPlus, Pencil,

  Trash2, Settings2, X, Cpu, Activity, Box, Maximize2,

  SlidersHorizontal, Eye, PanelRightClose, PanelRightOpen

} from 'lucide-react'

import DatasetManager from '../dataset/DatasetManager'
import TrainingPanel from '../training/TrainingPanel'
import type { DatasetBinding, PreparedDatasetInfo } from '../../types/dataset'
import type { NetworkConfig } from '../../types/network'
import './ModelStudio.css'




type Kind = 'input' | 'dense' | 'conv' | 'pool' | 'flatten' | 'dropout' | 'batchnorm' | 'add' | 'activation' | 'submodel'

type Data = {

  label: string

  kind: Kind

  params: Record<string, string | number | boolean | number[]>

  category: string

  submodel?: SubModelArchitecture

}

type StudioNode = Node<Data, 'studioNode'>

type StudioEdge = Edge

type SubModelSummary = {
  name: string
}

type SubModelArchitecture = {
  name: string
  nodes: StudioNode[]
  edges: StudioEdge[]
  input_shape?: number[]
  output_shape?: number[]
}

type ModelPackage = {
  name: string
  sections?: Record<string, unknown>
  has_model: boolean
  legacy?: boolean
}

type PackageFile = {

  format: 'ailab'

  version: 1

  name: string

  nodes: StudioNode[]

  edges: StudioEdge[]

}



const definitions: Record<Kind, {

  label: string

  category: string

  description: string

  params: Record<string, string | number | boolean | number[]>

}> = {

  input: {
    label: 'Input', category: 'ورودی',
    description: 'Input data shape',
    params: { input_mode: 'vector', input_shape: [128] }
  },

  conv: {

    label: 'Conv2D', category: 'CNN',

    description: 'Two-dimensional convolution',

    params: { filters: 32, kernel_size: '3 × 3', strides: 1, padding: 'same', activation: 'linear' }

  },

  pool: {

    label: 'Max Pooling', category: 'CNN',

    description: 'Spatial downsampling',

    params: { pool_size: '2 × 2', strides: 2, padding: 'valid' }

  },

  dense: {

    label: 'Dense', category: 'هسته',

    description: 'لایه تمام‌متصل',

    params: { units: 128, use_bias: true, activation: 'linear' }

  },

  flatten: {

    label: 'Flatten', category: 'هسته',

    description: 'Convert feature maps to vector',

    params: {}

  },

  dropout: {

    label: 'Dropout', category: 'هسته',

    description: 'لایه منظم‌سازی',

    params: { rate: 0.25 }

  },

  batchnorm: {

    label: 'Batch Normalization', category: 'هسته',

    description: 'نرمال‌سازی خروجی‌های لایه',

    params: { momentum: 0.99, epsilon: 0.001 }

  },

  add: {

    label: 'Add', category: 'عملیات',

    description: 'Merge multiple input tensors',

    params: {}

  },

  activation: {

    label: '', category: 'فعال‌سازها',

    description: 'اعمال تابع فعال‌ساز',

    params: { function: 'ReLU' }

  },

  submodel: {
    label: 'SubModel',
    category: 'SubModel',
    description: 'Nested neural network architecture',
    params: {}
  }

}



const groups = [

  { id: 'Core', title: 'هسته', subtitle: 'لایه‌های پایه', icon: Cpu, items: ['input', 'dense', 'flatten', 'dropout', 'batchnorm'] as Kind[] },

  { id: 'CNN', title: 'CNN', subtitle: 'لایه‌های کانولوشنی', icon: Layers, items: ['conv', 'pool'] as Kind[] },

  { id: 'Operations', title: 'عملیات', subtitle: 'عملیات تنسوری', icon: GitBranch, items: ['add'] as Kind[] },

  { id: 'Activations', title: 'فعال‌سازها', subtitle: 'توابع فعال‌ساز', icon: Zap, items: ['activation'] as Kind[] }

]



const icons: Record<Kind, typeof Cpu> = {
  input: Network,

  dense: Cpu, conv: Layers, pool: Box, flatten: Network,

  dropout: Activity, batchnorm: SlidersHorizontal,

  add: GitBranch, activation: Zap, submodel: Box

}



const activationOptions = ['linear', 'ReLU', 'Leaky ReLU', 'Sigmoid', 'Tanh', 'Softmax', 'GELU', 'ELU']

const paddingOptions = ['same', 'valid']

const kernelOptions = ['1 × 1', '3 × 3', '5 × 5', '7 × 7']

const poolOptions = ['2 × 2', '3 × 3', '4 × 4']



function StudioNodeView({ data, selected }: NodeProps<StudioNode>) {

  const Icon = icons[data.kind]

  const params = Object.entries(data.params).filter(

    ([key]) =>

      (data.kind !== 'dense' || key !== 'use_bias') &&

      (data.kind !== 'conv' || !['strides', 'padding'].includes(key)) &&

      (data.kind !== 'pool' || key === 'pool_size')

  )



  return (

    <div className={`studio-node kind-${data.kind} ${selected ? 'selected' : ''}`}>

      <Handle type="target" position={Position.Left} className="node-handle input-handle" />

      {data.kind === 'batchnorm' ? (

        <div className="batchnorm-content">

          <span className="node-icon"><Icon size={17} /></span>

          <div className="node-title">BatchNorm</div>

        </div>

      ) : (

        <>

          <div className="node-topline">

            {data.kind === 'pool' ? null : data.kind === 'dense' || data.kind === 'conv' ? (

              <span className="dense-label">{data.label}</span>

            ) : (

              <>

                <span className="node-icon"><Icon size={17} /></span>

                <span className="node-category">{data.category}</span>

              </>

            )}

            <span className="node-index">لایه</span>

          </div>

          {data.kind === 'dense' || data.kind === 'conv' ? (

            <div className={data.kind === 'conv' ? 'node-params conv-compact' : 'node-params dense-compact'}>

              {params.filter(([key]) => (data.kind === 'dense' && (key === 'units' || key === 'activation')) || (data.kind === 'conv' && (key === 'filters' || key === 'kernel_size' || key === 'activation'))).map(([key, value]) => (

                <span key={key}>

                  <strong>{String(value)}</strong>

                </span>

              ))}

            </div>

          ) : (

            <>

              {data.kind === 'pool' ? (

                <>

                  <div className="pool-title"><span>Max</span><span>Pool</span></div>

                  <div className="pool-size-value">{String(data.params.pool_size)}</div>

                </>

              ) : (

                <div className="node-title">{data.label}</div>

              )}

              {data.kind !== 'pool' && (

                <div className="node-description">{definitions[data.kind].description}</div>

              )}

              {data.kind !== 'pool' && params.length > 0 && (

                <div className="node-params">

                  {data.kind === 'input' ? (
  String(data.params.input_mode || 'vector') === 'vector' ? (
    <div className="input-node-summary">
      <strong>{(data.params.input_shape as number[] | undefined)?.[0] || 128}</strong>
    </div>
  ) : (
    <div className="input-node-summary input-dimensions">
      {(data.params.input_shape as number[] | undefined)?.map((value, index) => (
        <strong key={index}>{value}</strong>
      ))}
    </div>
  )
) : params.slice(0, 4).map(([key, value]) => (
  <span key={key}>
    <b>{key.replaceAll('_', ' ')}</b>
    <strong>
      {data.kind === 'dropout' && key === 'rate'
        ? `${Math.round(Number(value) * 100)}%`
        : String(value)}
    </strong>
  </span>
))}

                </div>

              )}

            </>

          )}

        </>

      )}

      <Handle type="source" position={Position.Right} className="node-handle output-handle" />

    </div>

  )

}



const nodeTypes = { studioNode: StudioNodeView }



function StudioWorkspace({ activeTab, children, preparedDataset, sourceDatasetFile, sourceDatasetSelection, trainingConfig, onTrainingConfigChange, nodesState, edgesState }: {
  activeTab: 'model' | 'data' | 'training'
  children: any
  preparedDataset: PreparedDatasetInfo | null
  sourceDatasetFile: File | null
  sourceDatasetSelection: Record<string, unknown>
  trainingConfig: NetworkConfig
  onTrainingConfigChange: (config: NetworkConfig) => void
  nodesState: ReturnType<typeof useNodesState<StudioNode>>
  edgesState: ReturnType<typeof useEdgesState<StudioEdge>>
}) {
  const [nodes, setNodes, onNodesChange] = nodesState
  const [edges, setEdges, onEdgesChange] = edgesState

  const [selectedId, setSelectedId] = useState<string | null>(null)

  const [activeGroup, setActiveGroup] = useState('Core')
  const [libraryView, setLibraryView] = useState<'components' | 'submodels'>('components')
  const [submodels, setSubmodels] = useState<SubModelSummary[]>([])
  const [submodelsLoading, setSubmodelsLoading] = useState(false)
  const [submodelsError, setSubmodelsError] = useState('')
  const [submodelSaving, setSubmodelSaving] = useState(false)

  const [search, setSearch] = useState('')

  const [name, setName] = useState('Untitled Architecture')

  const [inspectorOpen, setInspectorOpen] = useState(true)

  const [notice, setNotice] = useState('')

  const [confirmClear, setConfirmClear] = useState(false)
  const [overwriteRequest, setOverwriteRequest] = useState<{ packageName: string; pack: PackageFile } | null>(null)
  const [packageModalOpen, setPackageModalOpen] = useState(false)
  const [packages, setPackages] = useState<ModelPackage[]>([])
  const [packagesLoading, setPackagesLoading] = useState(false)
  const [packagesError, setPackagesError] = useState('')
  const [packageSearch, setPackageSearch] = useState('')
  const [loadingPackage, setLoadingPackage] = useState<string | null>(null)
  const [projectExists, setProjectExists] = useState(false)
  const [projectBusy, setProjectBusy] = useState(false)



  const fileRef = useRef<HTMLInputElement>(null)

  const { screenToFlowPosition, fitView } = useReactFlow()

  const selectedNode = nodes.find(node => node.id === selectedId) ?? null



  const visibleItems = useMemo(() => {

    const group = groups.find(item => item.id === activeGroup)

    return (group?.items ?? []).filter(kind =>

      definitions[kind].label.toLowerCase().includes(search.toLowerCase())

    )

  }, [activeGroup, search])



  const fetchSubModels = async () => {
    setSubmodelsLoading(true)
    setSubmodelsError('')
    try {
      const response = await fetch('http://127.0.0.1:8000/api/submodels')
      const payload = await response.json()
      if (!response.ok) throw new Error(payload.detail || 'دریافت فهرست SubModel ناموفق بود.')
      if (!Array.isArray(payload.submodels)) throw new Error('ساختار پاسخ SubModel نامعتبر است.')
      setSubmodels(payload.submodels.filter((item: any) => item && typeof item.name === 'string'))
    } catch (error) {
      setSubmodelsError(error instanceof Error ? error.message : 'خطا در دریافت SubModelها')
      setSubmodels([])
    } finally {
      setSubmodelsLoading(false)
    }
  }

  const saveSubModel = async () => {
    if (nodes.length === 0) {
      setSubmodelsError('Canvas is empty. Add nodes before saving a SubModel.')
      return
    }

    const requestedName = window.prompt('SubModel name:', 'New SubModel')
    if (requestedName === null) return

    const submodelName = requestedName.trim()
    if (!submodelName) {
      setSubmodelsError('SubModel name cannot be empty.')
      return
    }

    setSubmodelsError('')
    setSubmodelSaving(true)

    try {
      const persist = (overwrite: boolean) => fetch(
        'http://127.0.0.1:8000/api/submodels',
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            format: 'neural-lab-submodel',
            version: 1,
            name: submodelName,
            nodes,
            edges,
            overwrite
          })
        }
      )

      let response = await persist(false)

      if (response.status === 409) {
        const confirmed = window.confirm(
          `SubModel "${submodelName}" already exists. Replace it?`
        )
        if (!confirmed) return
        response = await persist(true)
      }

      const payload = await response.json()
      if (!response.ok) {
        throw new Error(payload.detail || 'SubModel save failed.')
      }

      await fetchSubModels()
      setNotice(`SubModel "${payload.name}" saved successfully.`)
    } catch (error) {
      setSubmodelsError(error instanceof Error ? error.message : 'SubModel save failed.')
    } finally {
      setSubmodelSaving(false)
    }
  }
  const addSubModel = async (item: SubModelSummary) => {
    setSubmodelsError('')
    try {
      const response = await fetch(
        `http://127.0.0.1:8000/api/submodels/${encodeURIComponent(item.name)}`
      )
      const payload = await response.json()
      if (!response.ok) throw new Error(payload.detail || 'بارگذاری SubModel ناموفق بود.')

      const architecture = payload as SubModelArchitecture
      const valid =
        typeof architecture.name === 'string' &&
        Array.isArray(architecture.nodes) &&
        Array.isArray(architecture.edges) &&
        architecture.nodes.every(node =>
          node &&
          typeof node.id === 'string' &&
          node.type === 'studioNode' &&
          node.data &&
          !!definitions[node.data.kind as Kind]
        )

      if (!valid) throw new Error('ساختار معماری SubModel معتبر نیست.')

      const id = `submodel-${Date.now()}-${Math.random().toString(36).slice(2, 7)}`
      const offset = nodes.length % 8
      const position = screenToFlowPosition({
        x: window.innerWidth * 0.43 + offset * 34,
        y: window.innerHeight * 0.53 + offset * 24
      })

      const node: StudioNode = {
        id,
        type: 'studioNode',
        position,
        data: {
          label: architecture.name,
          kind: 'submodel',
          category: 'SubModel',
          params: { submodel_name: architecture.name },
          submodel: {
            name: architecture.name,
            nodes: architecture.nodes,
            edges: architecture.edges
          }
        }
      }

      setNodes(current => [...current, node])
      setSelectedId(id)
      setNotice(`SubModel "${architecture.name}" به معماری اضافه شد.`)
    } catch (error) {
      setSubmodelsError(error instanceof Error ? error.message : 'خطا در بارگذاری SubModel')
    }
  }
  const addNode = useCallback((kind: Kind) => {

    const definition = definitions[kind]

    const id = `${kind}-${Date.now()}-${Math.random().toString(36).slice(2, 7)}`

    const offset = nodes.length % 8

    const position = screenToFlowPosition({

      x: window.innerWidth * 0.43 + offset * 34,

      y: window.innerHeight * 0.53 + offset * 24

    })

    const node: StudioNode = {

      id, type: 'studioNode', position,

      data: {

        label: definition.label, kind,

        category: definition.category,

        params: { ...definition.params }

      }

    }

    setNodes(current => [...current, node])

    setSelectedId(id)

    setNotice(`${definition.label} added to canvas`)

  }, [nodes.length, screenToFlowPosition, setNodes])



  const updateSelected = useCallback((key: string, value: string | number | boolean | number[]) => {

    if (!selectedId) return

    setNodes(current => current.map(node =>

      node.id === selectedId

        ? {

            ...node,

            data: {

              ...node.data,

              ...(key === 'label'

                ? { label: String(value) }

                : { params: { ...node.data.params, [key]: value } })

            }

          }

        : node

    ))

  }, [selectedId, setNodes])



  const removeSelected = useCallback(() => {

    if (!selectedId) return

    setNodes(current => current.filter(node => node.id !== selectedId))

    setEdges(current => current.filter(edge =>

      edge.source !== selectedId && edge.target !== selectedId

    ))

    setSelectedId(null)

    setNotice('لایه حذف شد')

  }, [selectedId, setNodes, setEdges])



  const createArchitecture = async () => {
    if ((projectExists || nodes.length > 0 || edges.length > 0) &&
      !window.confirm('معماری فعلی پاک شود و یک معماری جدید ساخته شود؟')) return
    const requestedName = window.prompt('نام معماری جدید را وارد کنید:', 'New Architecture')
    if (requestedName === null) return
    const projectName = requestedName.trim()
    if (!projectName) {
      setNotice('نام معماری نمی‌تواند خالی باشد.')
      return
    }
    setProjectBusy(true)
    try {
      const response = await fetch('http://127.0.0.1:8000/api/projects', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name: projectName }),
      })
      const result = await response.json()
      if (!response.ok) throw new Error(result.detail || 'ساخت معماری ناموفق بود.')
      const emptyArchitecture: PackageFile = {
        format: 'ailab',
        version: 1,
        name: result.name,
        nodes: [],
        edges: [],
      }
      const saveResponse = await fetch(
        `http://127.0.0.1:8000/api/models/packages/${encodeURIComponent(result.name)}/model/save`,
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ config: emptyArchitecture, overwrite: false }),
        }
      )
      const saveResult = await saveResponse.json()
      if (!saveResponse.ok) {
        await fetch(`http://127.0.0.1:8000/api/projects/${encodeURIComponent(result.name)}`, {
          method: 'DELETE',
        })
        throw new Error(saveResult.detail || 'ذخیره معماری خالی ناموفق بود.')
      }
      setNodes([])
      setEdges([])
      setSelectedId(null)
      setName(result.name)
      setProjectExists(true)
      setOverwriteRequest(null)
      setNotice('معماری جدید ساخته شد.')
    } catch (error) {
      setNotice(error instanceof Error ? error.message : 'ساخت معماری ناموفق بود.')
    } finally {
      setProjectBusy(false)
    }
  }

  const renameArchitecture = async () => {
    if (!projectExists) {
      setNotice('ابتدا معماری را ذخیره کنید.')
      return
    }
    const requestedName = window.prompt('نام جدید معماری:', name)
    if (requestedName === null) return
    const newName = requestedName.trim()
    if (!newName || newName === name) return
    setProjectBusy(true)
    try {
      const response = await fetch(
        `http://127.0.0.1:8000/api/projects/${encodeURIComponent(name)}`,
        {
          method: 'PATCH',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ new_name: newName }),
        }
      )
      const result = await response.json()
      if (!response.ok) throw new Error(result.detail || 'تغییر نام معماری ناموفق بود.')
      setName(result.name)
      setNotice('نام معماری تغییر کرد.')
      void fetchPackages()
    } catch (error) {
      setNotice(error instanceof Error ? error.message : 'تغییر نام ناموفق بود.')
    } finally {
      setProjectBusy(false)
    }
  }

  const deleteArchitecture = async () => {
    if (!projectExists) {
      setNotice('پروژه ذخیره‌شده‌ای برای حذف وجود ندارد.')
      return
    }
    if (!window.confirm(`تمام اطلاعات پروژه «${name}» حذف شود؟ این عمل برگشت‌پذیر نیست.`)) return
    setProjectBusy(true)
    try {
      const response = await fetch(
        `http://127.0.0.1:8000/api/projects/${encodeURIComponent(name)}`,
        { method: 'DELETE' }
      )
      const result = await response.json()
      if (!response.ok) throw new Error(result.detail || 'حذف معماری ناموفق بود.')
      setNodes([])
      setEdges([])
      setSelectedId(null)
      setName('Untitled Architecture')
      setProjectExists(false)
      setOverwriteRequest(null)
      setNotice('پروژه حذف شد.')
      void fetchPackages()
    } catch (error) {
      setNotice(error instanceof Error ? error.message : 'حذف پروژه ناموفق بود.')
    } finally {
      setProjectBusy(false)
    }
  }

  const ensureProjectExists = async (projectName: string): Promise<string> => {
    const listResponse = await fetch('http://127.0.0.1:8000/api/projects')
    const listData = await listResponse.json()
    if (!listResponse.ok) throw new Error(listData.detail || 'دریافت فهرست پروژه‌ها ناموفق بود.')
    const existing = (Array.isArray(listData.projects) ? listData.projects : [])
      .find((project: { name: string }) => project.name.toLocaleLowerCase() === projectName.toLocaleLowerCase())
    if (existing) return existing.name

    const createResponse = await fetch('http://127.0.0.1:8000/api/projects', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name: projectName }),
    })
    const createData = await createResponse.json()
    if (!createResponse.ok) throw new Error(createData.detail || 'ساخت پروژه برای ذخیره‌سازی ناموفق بود.')
    return createData.name as string
  }

  const clearCanvas = () => {

    setNodes([])

    setEdges([])

    setSelectedId(null)

    setConfirmClear(false)

    setNotice('صفحه پاک شد')

  }



  const savePackage = async (
    overwrite = false,
    savedPack?: PackageFile,
    savedName?: string,
    jobId?: string,
    trainingStatus?: string
  ) => {
    const requestedName = (savedName ?? name).trim().replace(/\.ailab$/i, '')
    if (!requestedName || requestedName.length > 80) {
      setNotice('نام معماری باید بین ۱ تا ۸۰ نویسه باشد.')
      return
    }

    try {
      const packageName = await ensureProjectExists(requestedName)
      const pack: PackageFile = {
        ...(savedPack ?? { format: 'ailab', version: 1, name: packageName, nodes, edges }),
        name: packageName,
      }

      const complete = Boolean(jobId && trainingStatus === 'completed')
      const response = await fetch(
        `http://127.0.0.1:8000/api/models/packages/${encodeURIComponent(packageName)}/${complete ? 'complete/save' : 'model/save'}`,
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(complete ? { config: pack, job_id: jobId, overwrite } : { config: pack, overwrite }),
        }
      )

      const result = await response.json()
      if (!response.ok) {
        const detail = typeof result.detail === 'string' ? result.detail : 'Server save failed.'
        if (!overwrite && (response.status === 409 || /already exists|overwrite|confirm/i.test(detail))) {
          setOverwriteRequest({ packageName, pack })
          return
        }
        throw new Error(detail)
      }

      let datasetSaved = false
      if (!complete && sourceDatasetFile) {
        const formData = new FormData()
        formData.append('file', sourceDatasetFile)
        formData.append('selection', JSON.stringify(sourceDatasetSelection))
        formData.append('overwrite', String(overwrite))
        const dataResponse = await fetch(
          `http://127.0.0.1:8000/api/models/packages/${encodeURIComponent(packageName)}/data/save`,
          { method: 'POST', body: formData },
        )
        const dataResult = await dataResponse.json()
        if (!dataResponse.ok) {
          const detail = typeof dataResult.detail === 'string' ? dataResult.detail : 'Dataset save failed.'
          throw new Error(`معماری ذخیره شد، اما ذخیره دیتاست ناموفق بود: ${detail}`)
        }
        datasetSaved = true
      }

      setName(packageName)
      setProjectExists(true)
      setOverwriteRequest(null)
      setNotice(complete
        ? 'پکیج کامل شامل معماری، Tensorهای آماده، وزن‌ها و گزارش آموزش ذخیره شد.'
        : datasetSaved
          ? 'معماری و فایل دیتاست در پکیج ذخیره شدند.'
          : (overwrite ? 'معماری بازنویسی شد؛ فایل دیتاستی برای ذخیره انتخاب نشده بود.' : 'معماری ذخیره شد؛ فایل دیتاستی برای ذخیره انتخاب نشده بود.'))
      void fetchPackages()
    } catch (error) {
      setNotice(error instanceof Error ? error.message : 'ذخیره معماری ناموفق بود.')
    }
  }

  const loadPackage = async (file?: File): Promise<boolean> => {
    if (!file) return false
    if ((projectExists || nodes.length > 0 || edges.length > 0) &&
      !window.confirm('معماری فعلی جایگزین شود؟ تغییرات ذخیره‌نشده از بین می‌روند.')) {
      if (fileRef.current) fileRef.current.value = ''
      return false
    }
    try {

      const pack = JSON.parse(await file.text()) as PackageFile

      const valid =

        pack?.format === 'ailab' &&

        pack?.version === 1 &&

        Array.isArray(pack.nodes) &&

        Array.isArray(pack.edges) &&

        pack.nodes.every(node =>

          typeof node.id === 'string' &&

          node.type === 'studioNode' &&

          !!node.position &&

          typeof node.position.x === 'number' &&

          typeof node.position.y === 'number' &&

          !!node.data &&

          !!definitions[node.data.kind as Kind] &&

          typeof node.data.label === 'string' &&

          typeof node.data.params === 'object'

        ) &&

        pack.edges.every(edge =>

          typeof edge.id === 'string' &&

          typeof edge.source === 'string' &&

          typeof edge.target === 'string'

        )

      if (!valid) throw new Error('Invalid package')

      setNodes(pack.nodes)

      setEdges(pack.edges)

      setName(pack.name || 'Imported Architecture')
      setProjectExists(false)

      setSelectedId(null)

      setNotice('بسته معماری بارگذاری شد')

      window.setTimeout(() => fitView({ padding: 0.25 }), 100)
      if (fileRef.current) fileRef.current.value = ''
      return true

    } catch {

      setNotice('بسته .ailab نامعتبر است')
      if (fileRef.current) fileRef.current.value = ''
      return false

    }
  }



  const fetchPackages = async () => {
    setPackagesLoading(true)
    setPackagesError('')
    try {
      const response = await fetch('http://127.0.0.1:8000/api/models/packages')
      const data = await response.json()
      if (!response.ok) throw new Error(data.detail || 'Failed to retrieve packages.')
      setPackages(Array.isArray(data.packages) ? data.packages : [])
    } catch (error) {
      setPackagesError(error instanceof Error ? error.message : 'Failed to retrieve packages.')
    } finally {
      setPackagesLoading(false)
    }
  }

  const openPackageModal = () => {
    setPackageSearch('')
    setPackageModalOpen(true)
    void fetchPackages()
  }

  const loadServerPackage = async (pkg: ModelPackage) => {
    if (!pkg.has_model || loadingPackage) return
    setLoadingPackage(pkg.name)
    setPackagesError('')
    try {
      const url = 'http://127.0.0.1:8000/api/models/packages/' +
        encodeURIComponent(pkg.name) + '/model/load'
      const response = await fetch(url)
      const payload = await response.json()

      if (!response.ok) throw new Error(payload.detail || 'Package loading failed.')

      if (
        payload?.format !== 'ailab' ||
        payload?.version !== 1 ||
        !Array.isArray(payload.nodes) ||
        !Array.isArray(payload.edges)
      ) {
        throw new Error('??? ???? ????? ???? ???? ???????? ?? Model Studio ????.')
      }

      const file = new File(
        [JSON.stringify(payload)],
        pkg.name + '.ailab',
        { type: 'application/json' }
      )
      const loaded = await loadPackage(file)
      if (loaded) {
        setProjectExists(true)
        setPackageModalOpen(false)
      }
    } catch (error) {
      setPackagesError(error instanceof Error ? error.message : 'Package loading failed.')
    } finally {
      setLoadingPackage(null)
    }
  }
  const renderParameter = (key: string, value: string | number | boolean | number[]) => {
    if (Array.isArray(value)) {
      return (
        <label key={key}>
          {key.replaceAll('_', ' ')}
          <input
            value={value.join(', ')}
            onChange={event => {
              const parsed = event.target.value.split(',').map(item => Number(item.trim()))
              if (parsed.length && parsed.every(item => Number.isInteger(item) && item > 0)) {
                updateSelected(key, parsed)
              }
            }}
          />
        </label>
      )
    }


    if (typeof value === 'boolean') {

      return (

        <label className="inspector-toggle" key={key}>

          <span>{key.replaceAll('_', ' ')}</span>

          <input type="checkbox" checked={value}

            onChange={event => updateSelected(key, event.target.checked)} />

          <i />

        </label>

      )

    }

    if (key === 'activation' || key === 'function') {

      return (

        <label key={key}>

          {key.replaceAll('_', ' ')}

          <select value={String(value)} onChange={event => updateSelected(key, event.target.value)}>

            {activationOptions.map(item => <option key={item}>{item}</option>)}

          </select>

        </label>

      )

    }

    if (key === 'padding') {

      return (

        <label key={key}>

          Padding

          <select value={String(value)} onChange={event => updateSelected(key, event.target.value)}>

            {paddingOptions.map(item => <option key={item}>{item}</option>)}

          </select>

        </label>

      )

    }

    if (key === 'kernel_size' || key === 'pool_size') {

      const options = key === 'kernel_size' ? kernelOptions : poolOptions

      return (

        <label key={key}>

          {key.replaceAll('_', ' ')}

          <select value={String(value)} onChange={event => updateSelected(key, event.target.value)}>

            {options.map(item => <option key={item}>{item}</option>)}

          </select>

        </label>

      )

    }

    return (

      <label key={key}>

        {key.replaceAll('_', ' ')}

        <input

          type={typeof value === 'number' ? 'number' : 'text'}

          min={typeof value === 'number' ? 0 : undefined}

          step={typeof value === 'number' && value < 1 ? 0.001 : 1}

          value={String(value)}

          onChange={event => updateSelected(

            key,

            typeof value === 'number' ? Number(event.target.value) : event.target.value

          )}

        />

      </label>

    )

  }



  return (

    <main className={`model-studio ${activeTab === 'data' ? 'model-studio--data' : activeTab === 'training' ? 'model-studio--training' : ''}`}>

      <header className="studio-header">

        <div className="studio-brand">

          <div className="brand-mark"><Network size={21} /></div>

          <div>

            <strong>آزمایشگاه عصبی</strong>

            <small>محیط طراحی معماری مدل</small>

          </div>

        </div>

        <div className="studio-project">

          <span className="project-label">پروژه</span>

          <input value={name} onChange={event => {
            setName(event.target.value)
            setProjectExists(false)
          }} aria-label="Architecture name" />

          <span className="saved-indicator"><i /> LOCAL WORKSPACE</span>

        </div>

        <div className="header-actions">

          <button type="button" onClick={() => void createArchitecture()} disabled={projectBusy}>
            <FolderPlus size={16} /> New
          </button>
          <button type="button" onClick={openPackageModal}><FolderOpen size={16} /> Load</button>
          <button type="button" onClick={() => void renameArchitecture()} disabled={!projectExists || projectBusy}>
            <Pencil size={15} /> Rename
          </button>
          <button type="button" onClick={() => void deleteArchitecture()} disabled={!projectExists || projectBusy}>
            <Trash2 size={15} /> Delete
          </button>
          <button className="primary-action" onClick={() => void savePackage()} disabled={projectBusy}>
            <Save size={16} /> Save
          </button>

          <input ref={fileRef} type="file" accept=".ailab" hidden

            onChange={event => loadPackage(event.target.files?.[0])} />
          

        </div>

      </header>

      <section className="studio-data-view" style={{ display: activeTab === 'data' ? 'block' : 'none' }}>
  {children}
</section>
      {activeTab === 'training' && <section className="studio-training-view"><TrainingPanel config={trainingConfig} onConfigChange={onTrainingConfigChange} preparedDataset={preparedDataset} modelName={name} onModelNameChange={value => { setName(value); setProjectExists(false) }} onSavePackage={async (jobId: string | null, status: string) => { await savePackage(false, undefined, undefined, jobId ?? undefined, status) }} /></section>}



{activeTab === 'model' && (<section className="studio-toolbar">

        <div className="toolbar-top">

          <div className="toolbar-heading">

            <span>کتابخانه اجزا</span>

            <small>شبکه عصبی خود را طراحی کنید</small>

          </div>

          <div className="toolbar-tabs">

            {groups.map(group => {

              const Icon = group.icon

              return (

                <button key={group.id} className={activeGroup === group.id ? 'active' : ''}

                  onClick={() => setActiveGroup(group.id)}>

                  <Icon size={16} /><span>{group.title}</span><small>{group.items.length}</small>

                </button>

              )

            })}
            <button
              className={libraryView === 'submodels' ? 'active' : ''}
              onClick={() => {
                setLibraryView('submodels')
                setSearch('')
                void fetchSubModels()
              }}
            >
              <Box size={16} /><span>SubModel</span><small>{submodels.length}</small>
            </button>

          </div>

          <div className="toolbar-search">

            <Search size={16} />

            <input value={search} onChange={event => setSearch(event.target.value)} placeholder={libraryView === "submodels" ? "جست‌وجوی SubModel..." : "جست‌وجوی اجزا..."} />

            {search && <button type="button" onClick={() => setSearch('')}><X size={14} /></button>}

          </div>

        </div>

        <div className="toolbar-bottom">

          <div className="toolbar-group-info">

            <span className="group-indicator" />

            <div>

              <strong>{libraryView === 'submodels' ? 'SubModel' : groups.find(item => item.id === activeGroup)?.title}</strong>

              <small>{libraryView === 'submodels' ? 'معماری‌های ذخیره‌شده در مخزن SubModel' : groups.find(item => item.id === activeGroup)?.subtitle}</small>

            </div>

          </div>

          <div className="toolbar-components">
            {libraryView === 'components' ? (
              <>
                {visibleItems.map(kind => {
                  const Icon = icons[kind]
                  return (
                    <button key={kind} className={`component-tool kind-tool-${kind}`}
                      onClick={() => addNode(kind)} title={`Add ${definitions[kind].label}`}>
                      <span className="component-icon"><Icon size={19} /></span>
                      <span className="component-copy">
                        <b>{definitions[kind].label}</b><small>{definitions[kind].category}</small>
                      </span>
                      <Plus size={15} className="component-plus" />
                    </button>
                  )
                })}
                {visibleItems.length === 0 && <span className="empty-tools">جزئیاتی یافت نشد</span>}
              </>
            ) : (
              <>
                <div className="submodel-actions" style={{display:"flex",alignItems:"center",gap:8,padding:"4px 10px",border:"1px solid rgba(148,163,184,.3)",borderRadius:8}}><button type="button" onClick={() => void fetchSubModels()}><FolderOpen size={16} /> Load SubModel</button><button type="button" onClick={() => void saveSubModel()} disabled={submodelSaving || nodes.length === 0}><Save size={16} /> {submodelSaving ? 'Saving...' : 'Save SubModel'}</button></div>
                {submodelsLoading && <span className="empty-tools">در حال دریافت SubModelها...</span>}
                {submodelsError && <span className="empty-tools">{submodelsError}</span>}
                {!submodelsLoading && !submodelsError && submodels
                  .filter(item => item.name.toLowerCase().includes(search.trim().toLowerCase()))
                  .map(item => (
                    <button key={item.name}
                      className="component-tool kind-tool-submodel"
                      onClick={() => void addSubModel(item)}
                      title={`Add ${item.name}`}>
                      <span className="component-icon"><Box size={19} /></span>
                      <span className="component-copy">
                        <b>{item.name}</b><small>SubModel</small>
                      </span>
                      <Plus size={15} className="component-plus" />
                    </button>
                  ))}
                {!submodelsLoading && !submodelsError && submodels.length === 0 &&
                  <span className="empty-tools">هیچ SubModel ذخیره‌شده‌ای وجود ندارد.</span>}
              </>
            )}
          </div>

        </div>

      </section>) }

      <section className="studio-main">

        <div className="canvas-heading">

          <div className="canvas-title">

            <div className="canvas-title-icon"><GitBranch size={17} /></div>

            <div>

              <span className="eyebrow">محیط کار / معماری</span>

              <strong>نمودار شبکه</strong>

            </div>

            <div className="canvas-stats">

              <span><b>{nodes.length}</b> لایه‌ها</span><i />

              <span><b>{edges.length}</b> Connections</span>

            </div>

          </div>

          <div className="canvas-actions">

            <button onClick={() => fitView({ padding: 0.25 })}><Maximize2 size={15} /> Fit view</button>

            <button onClick={() => setConfirmClear(true)}><Trash2 size={15} /> Clear</button>

            <button className={inspectorOpen ? 'active' : ''} onClick={() => setInspectorOpen(value => !value)}>

              {inspectorOpen ? <PanelRightClose size={15} /> : <PanelRightOpen size={15} />} Inspector

            </button>

          </div>

        </div>



        <div className="studio-canvas">

          <ReactFlow

            nodes={nodes} edges={edges} nodeTypes={nodeTypes}

            onNodesChange={onNodesChange} onEdgesChange={onEdgesChange}

            onConnect={(connection: Connection) => setEdges(current => addEdge({

              ...connection, animated: true, style: { stroke: '#8198ff', strokeWidth: 2 }

            }, current))}

            onNodeClick={(_, node) => setSelectedId(node.id)}

            onPaneClick={() => setSelectedId(null)}

            onNodesDelete={deleted => {

              if (deleted.some(node => node.id === selectedId)) setSelectedId(null)

            }}

            fitView nodesConnectable nodesDraggable elementsSelectable

            zoomOnScroll panOnDrag selectionOnDrag

            deleteKeyCode={['Backspace', 'Delete']}

            defaultEdgeOptions={{ animated: true, style: { stroke: '#718cff', strokeWidth: 2 } }}

          >

            <Background color="#34425c" gap={24} size={1} />

            <Controls />

            <MiniMap nodeColor={node => {

              const kind = (node.data as Data).kind

              if (kind === 'conv' || kind === 'pool') return '#42b8d5'

              if (kind === 'activation') return '#b18af0'

              if (kind === 'add') return '#e6a45e'

              return '#718cff'

            }} maskColor="rgba(5, 9, 18, .72)" />

          </ReactFlow>



          {nodes.length === 0 && (

            <div className="canvas-empty">

              <div className="empty-visual">

                <div className="empty-ring ring-one" /><div className="empty-ring ring-two" />

                <div className="empty-center"><Network size={29} /></div>

              </div>

              <strong>معماری شبکه عصبی خود را بسازید</strong>

              <p>برای افزودن اولین لایه، یک جزء از کتابخانه بالا انتخاب کنید. برای اتصال لایه‌ها، از یک درگاه به درگاه دیگر بکشید.</p>

              <div className="empty-hints">

                <span><Plus size={12} /> افزودن لایه</span>

                <span><GitBranch size={12} /> CONNECT NODES</span>

                <span><Settings2 size={12} /> CONFIGURE</span>

              </div>

            </div>

          )}



          {notice && (

            <button className="studio-notice" onClick={() => setNotice('')}>

              <span className="notice-dot" />{notice}<X size={13} />

            </button>

          )}



          {confirmClear && (

            <div className="clear-overlay">

              <div className="clear-dialog">

                <div className="clear-icon"><Trash2 size={21} /></div>

                <strong>معماری پاک شود؟</strong>

                <p>تمام لایه‌ها و اتصال‌های این صفحه حذف خواهند شد.</p>

                <div>

                  <button onClick={() => setConfirmClear(false)}>انصراف</button>

                  <button className="confirm-delete" onClick={clearCanvas}>پاک‌سازی صفحه</button>

                </div>

              </div>

            </div>

          )}

        </div>

      </section>



      {inspectorOpen && (

        <aside className="studio-inspector">

          <div className="inspector-header">

            <div><span className="eyebrow">پنل ویژگی‌ها</span><strong>بررسی لایه</strong></div>

            <button onClick={() => setInspectorOpen(false)}><X size={17} /></button>

          </div>

          {selectedNode ? (

            <div className="inspector-content">

              <div className={`inspector-layer-icon kind-${selectedNode.data.kind}`}>

                {(() => { const Icon = icons[selectedNode.data.kind]; return <Icon size={23} /> })()}

              </div>

              <span className="inspector-type">{selectedNode.data.category}</span>

              <h3>{selectedNode.data.kind.toUpperCase()}</h3>

              <div className="inspector-section-title"><Eye size={14} /> GENERAL</div>

              <label>

                نام لایه

                <input value={selectedNode.data.label}

                  onChange={event => updateSelected('label', event.target.value)} />

              </label>

              {selectedNode.data.kind === 'input' && (
                <div className="input-node-settings">
                  <div className="inspector-section-title">تنظیمات ورودی</div>
                  <label>
                    نوع داده
                    <select
                      value={String(selectedNode.data.params.input_mode || 'vector')}
                      onChange={event => {
                        const mode = event.target.value
                        updateSelected('input_mode', mode)
                        updateSelected('input_shape', mode === 'vector' ? [128] : [28, 28, 1])
                      }}
                    >
                      <option value="vector">Vector (1D)</option>
                      <option value="image">Image (2D)</option>
                    </select>
                  </label>
                  {String(selectedNode.data.params.input_mode || 'vector') === 'vector' ? (
                    <label>
                      تعداد ویژگی‌ها
                      <input type="number" min="1" step="1"
                        value={Number((selectedNode.data.params.input_shape as number[] | undefined)?.[0] || 128)}
                        onChange={event => updateSelected('input_shape', [Math.max(1, Number(event.target.value) || 1)])}
                      />
                    </label>
                  ) : (
                    <>
                      {(['ارتفاع', 'عرض', 'کانال‌ها'] as const).map((label, index) => (
                        <label key={label}>
                          {label}
                          <input type="number" min="1" step="1"
                            value={Number((selectedNode.data.params.input_shape as number[] | undefined)?.[index] || [28, 28, 1][index])}
                            onChange={event => {
                              const shape = [...((selectedNode.data.params.input_shape as number[] | undefined) || [28, 28, 1])]
                              shape[index] = Math.max(1, Number(event.target.value) || 1)
                              updateSelected('input_shape', shape)
                            }}
                          />
                        </label>
                      ))}
                    </>
                  )}
                  <small>ابعاد تصویر به ترتیب ارتفاع، عرض و کانال ذخیره می‌شوند.</small>
                </div>
              )}

              {selectedNode.data.kind === 'submodel' && selectedNode.data.submodel && (
                <div className="inspector-section-title">
                  <Box size={14} /> SubModel · {selectedNode.data.submodel.name}
                  <small> · {selectedNode.data.submodel.nodes.length} nodes</small>
                </div>
              )}
              {Object.keys(selectedNode.data.params).length > 0 && selectedNode.data.kind !== 'input' && selectedNode.data.kind !== 'submodel' && (

                <>

                  <div className="inspector-section-title"><SlidersHorizontal size={14} /> PARAMETERS</div>

                  {Object.entries(selectedNode.data.params).map(([key, value]) =>

                    renderParameter(key, value)

                  )}

                </>

              )}

              <div className="inspector-node-id">

                <span>شناسه گره</span><code>{selectedNode.id}</code>

              </div>

              <button className="delete-layer" onClick={removeSelected}>

                <Trash2 size={15} /> حذف لایه

              </button>

            </div>

          ) : (

            <div className="inspector-empty">

              <div className="inspector-empty-icon"><Settings2 size={24} /></div>

              <strong>هیچ لایه‌ای انتخاب نشده است</strong>

              <p>برای مشاهده ویژگی‌ها و تنظیم پارامترها، یک گره از صفحه انتخاب کنید.</p>

              <span>برای شروع یک گره انتخاب کنید</span>

            </div>

          )}

          <div className="inspector-footer">

            <span><i /> LIVE EDITING</span>

            <small>آزمایشگاه عصبی · محیط طراحی مدل</small>

          </div>

        </aside>

      )}

      {overwriteRequest && (
        <div className="overwrite-overlay">
          <section className="overwrite-dialog" role="dialog" aria-modal="true">
            <div className="overwrite-dialog-icon">
              <Save size={23} />
            </div>
            <h2>Overwrite Package?</h2>
            <p>
              Package <strong>{overwriteRequest.packageName}.ailab</strong> already exists.
              Do you want to replace its current architecture?
            </p>
            <div className="overwrite-dialog-actions">
              <button
                type="button"
                className="overwrite-cancel"
                onClick={() => setOverwriteRequest(null)}
              >
                Cancel
              </button>
              <button
                type="button"
                className="overwrite-confirm"
                onClick={() => {
                  const pending = overwriteRequest
                  if (pending) {
                    void savePackage(true, pending.pack, pending.packageName)
                  }
                }}
              >
                Overwrite
              </button>
            </div>
          </section>
        </div>
      )}
      {packageModalOpen && (
        <div className="package-modal-overlay" onClick={() => setPackageModalOpen(false)}>
          <section className="package-modal" onClick={event => event.stopPropagation()}>
            <header className="package-modal-header">
              <div className="package-modal-heading">
                <span className="package-modal-icon"><FolderOpen size={20} /></span>
                <div>
                  <h2>Load Package</h2>
                  <p>Select a saved .ailab package from Neural Lab storage</p>
                </div>
              </div>
              <button type="button" className="package-modal-close"
                onClick={() => setPackageModalOpen(false)} aria-label="Close">
                <X size={19} />
              </button>
            </header>



            <div className="package-modal-search">
              <Search size={17} />
              <input
                value={packageSearch}
                onChange={event => setPackageSearch(event.target.value)}
                placeholder="Search packages..."
                autoFocus
              />
              <button type="button" onClick={() => void fetchPackages()}
                disabled={packagesLoading} title="Refresh package list">
                <Activity size={16} />
              </button>
            </div>

            {packagesError && <div className="package-modal-error">{packagesError}</div>}

            <div className="package-modal-list">
              {packagesLoading ? (
                <div className="package-modal-state">Loading packages...</div>
              ) : packages.filter(pkg =>
                pkg.name.toLowerCase().includes(packageSearch.trim().toLowerCase())
              ).length === 0 ? (
                <div className="package-modal-state">
                  <FolderOpen size={30} />
                  <strong>{packageSearch ? 'No matching packages' : 'No saved packages found'}</strong>
                  <span>Packages are loaded from the server saves directory.</span>
                </div>
              ) : (
                packages
                  .filter(pkg => pkg.name.toLowerCase().includes(packageSearch.trim().toLowerCase()))
                  .map(pkg => (
                    <div className={`package-modal-item ${pkg.has_model ? '' : 'unavailable'}`} key={pkg.name}>
                      <div className="package-modal-item-icon"><Box size={19} /></div>
                      <div className="package-modal-item-info">
                        <strong>{pkg.name}</strong>
                        <span>
                          {pkg.has_model ? 'Model data available' : 'No model data'}
                          {pkg.legacy ? ' ï¿½ Legacy package' : ''}
                        </span>
                        <small>
                          {Object.keys(pkg.sections ?? {}).filter(key => pkg.sections?.[key]).join(' ï¿½ ') || 'AILAB package'}
                        </small>
                      </div>
                      <button type="button"
                        disabled={!pkg.has_model || loadingPackage !== null}
                        onClick={() => void loadServerPackage(pkg)}>
                        {loadingPackage === pkg.name ? 'Loading...' : pkg.has_model ? 'Load' : 'Unavailable'}
                      </button>
                    </div>
                  ))
              )}
            </div>

            <footer className="package-modal-footer">
              <span>{packages.length} package{packages.length === 1 ? '' : 's'} found</span>
              <button type="button" onClick={() => setPackageModalOpen(false)}>Close</button>
            </footer>
          </section>
        </div>
      )}
    </main>

  )

}



const handleDatasetBindingChange = (_binding: DatasetBinding | null): void => {}
const handlePendingDatasetHandled = (): void => {}

export default function ModelStudio() {
  const [activeTab, setActiveTab] = useState<'model' | 'data' | 'training'>('model')
  const [nodes, setNodes, onNodesChange] = useNodesState<StudioNode>([])
  const [edges, setEdges, onEdgesChange] = useEdgesState<StudioEdge>([])

  const [dataConfig, setDataConfig] = useState<NetworkConfig>(() => ({
    architecture: 'MLP',
    task: 'classification',
    layers: [],
    preprocessing: { steps: [] },
  }))

  const sharedConfig = useMemo<NetworkConfig>(() => {
    const orderedNodes = [...nodes].sort(
      (a, b) => a.position.x - b.position.x || a.position.y - b.position.y
    )
    const denseNodes = orderedNodes.filter(node => node.data.kind === 'dense')

    const layers = orderedNodes.flatMap<NetworkConfig['layers'][number]>((node) => {
      const kind = node.data.kind
      if (kind === 'input') {
        const shape = node.data.params.input_shape
        const neurons = Array.isArray(shape) ? Number(shape[0]) : 0
        return [{
          id: node.id,
          kind: 'layer' as const,
          type: 'input' as const,
          neurons,
        }]
      }
      if (kind === 'dense') {
        const isLastDense = denseNodes.at(-1)?.id === node.id
        return [{
          id: node.id,
          kind: 'layer' as const,
          type: isLastDense ? 'output' as const : 'hidden' as const,
          neurons: Number(node.data.params.units) || 0,
        }]
      }
      if (kind === 'flatten') {
        return [{ id: node.id, kind: 'operation' as const, operation: 'flatten' as const }]
      }
      if (kind === 'activation') {
        const activation = String(node.data.params.function || 'relu').toLowerCase()
        const supported = ['relu', 'sigmoid', 'tanh', 'softmax', 'gelu', 'leaky_relu', 'none']
        return [{
          id: node.id,
          kind: 'activation' as const,
          activation: (supported.includes(activation) ? activation : 'relu') as
            'relu' | 'sigmoid' | 'tanh' | 'softmax' | 'gelu' | 'leaky_relu' | 'none',
        }]
      }
      return []
    })

    const hasConvolution = nodes.some(
      node => node.data.kind === 'conv' || node.data.kind === 'pool'
    )

    return {
      ...dataConfig,
      architecture: hasConvolution ? 'CNN' : dataConfig.architecture,
      layers,
      graph: { nodes, edges },
    }
  }, [dataConfig, nodes, edges])

  const handleConfigChange = useCallback((next: NetworkConfig) => {
    setDataConfig(next)

    if (next.graph && Array.isArray(next.graph.nodes) && Array.isArray(next.graph.edges)) {
      setNodes(next.graph.nodes as StudioNode[])
      setEdges(next.graph.edges as StudioEdge[])
    }
  }, [setNodes, setEdges])

  const [preparedDataset, setPreparedDataset] = useState<PreparedDatasetInfo | null>(null)
  const [sourceDatasetFile, setSourceDatasetFile] = useState<File | null>(null)
  const [sourceDatasetSelection, setSourceDatasetSelection] = useState<Record<string, unknown>>({})
  const handleSourceFileChange = useCallback((file: File | null, selection: Record<string, unknown>) => {
    setSourceDatasetFile(file)
    setSourceDatasetSelection(selection)
  }, [])

  return (
    <div className="neural-lab-tabs">
      <div className="neural-lab-tab-bar" role="tablist" aria-label="Neural Lab workspace">
        <button
          type="button"
          role="tab"
          aria-selected={activeTab === 'model'}
          className={`neural-lab-tab ${activeTab === 'model' ? 'active' : ''}`}
          onClick={() => setActiveTab('model')}
        >
          معماری
        </button>
        <button
          type="button"
          role="tab"
          aria-selected={activeTab === 'data'}
          className={`neural-lab-tab ${activeTab === 'data' ? 'active' : ''}`}
          onClick={() => setActiveTab('data')}
        >
          داده
        </button>
        <button
          type="button"
          role="tab"
          aria-selected={activeTab === 'training'}
          className={`neural-lab-tab ${activeTab === 'training' ? 'active' : ''}`}
          onClick={() => setActiveTab('training')}
        >
          آموزش
        </button>
      </div>

      <section className="neural-lab-tab-panel neural-lab-tab-panel--workspace" role="tabpanel">
        <ReactFlowProvider>
          <StudioWorkspace
            activeTab={activeTab}
            preparedDataset={preparedDataset}
            sourceDatasetFile={sourceDatasetFile}
            sourceDatasetSelection={sourceDatasetSelection}
            trainingConfig={sharedConfig}
            onTrainingConfigChange={handleConfigChange}
            nodesState={[nodes, setNodes, onNodesChange]}
            edgesState={[edges, setEdges, onEdgesChange]}
          >
            <DatasetManager
              config={sharedConfig}
              onConfigChange={handleConfigChange}
              onBindingChange={handleDatasetBindingChange}
              onPreparedChange={setPreparedDataset}
              onSourceFileChange={handleSourceFileChange}
              pendingDataset={null}
              onPendingDatasetHandled={handlePendingDatasetHandled}
            />
          </StudioWorkspace>
        </ReactFlowProvider>
      </section>
    </div>
  )
}












